"""
Interloquial Experiment - Data Export

This module exports experiment data for external analysis or backup.
"""

import pandas as pd
from datetime import datetime
from connect import get_responses, get_outputs, get_participants


def export_to_csv(output_dir: str = '.'):
    """Export all data to CSV files."""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    # Export participants
    participants = pd.DataFrame(get_participants(completed_only=False))
    participants_file = f"{output_dir}/participants_{timestamp}.csv"
    participants.to_csv(participants_file, index=False)
    print(f"Exported {len(participants)} participants to {participants_file}")

    # Export responses
    responses = pd.DataFrame(get_responses())
    responses_file = f"{output_dir}/responses_{timestamp}.csv"
    responses.to_csv(responses_file, index=False)
    print(f"Exported {len(responses)} responses to {responses_file}")

    # Export outputs
    outputs = pd.DataFrame(get_outputs())
    outputs_file = f"{output_dir}/outputs_{timestamp}.csv"
    outputs.to_csv(outputs_file, index=False)
    print(f"Exported {len(outputs)} outputs to {outputs_file}")

    return participants_file, responses_file, outputs_file


def export_to_excel(output_file: str = None):
    """Export all data to a single Excel file with multiple sheets."""
    if output_file is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = f"experiment_data_{timestamp}.xlsx"

    participants = pd.DataFrame(get_participants(completed_only=False))
    responses = pd.DataFrame(get_responses())
    outputs = pd.DataFrame(get_outputs())

    # Calculate summary statistics
    if len(responses) > 0:
        responses['overall_score'] = (
            responses['dimension_1_score'] +
            responses['dimension_2_score'] +
            responses['dimension_3_score']
        ) / 3

        summary = responses.groupby(['style', 'category']).agg({
            'overall_score': ['count', 'mean', 'std', 'min', 'max']
        }).round(2)
        summary.columns = ['count', 'mean', 'std', 'min', 'max']
    else:
        summary = pd.DataFrame()

    # Write to Excel
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        participants.to_excel(writer, sheet_name='Participants', index=False)
        responses.to_excel(writer, sheet_name='Responses', index=False)
        outputs.to_excel(writer, sheet_name='Outputs', index=False)
        summary.to_excel(writer, sheet_name='Summary')

    print(f"Exported all data to {output_file}")
    return output_file


def export_for_spss(output_dir: str = '.'):
    """
    Export data in a format suitable for SPSS analysis.
    Creates a single flat file with all relevant variables.
    """
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    responses = pd.DataFrame(get_responses())
    outputs = pd.DataFrame(get_outputs())

    if len(responses) == 0:
        print("No responses to export")
        return None

    # Merge with output metrics
    merged = responses.merge(
        outputs[['id', 'token_count_input', 'token_count_output', 'iterations', 'rework_count']],
        left_on='output_id',
        right_on='id',
        how='left',
        suffixes=('', '_output')
    )

    # Calculate derived variables
    merged['overall_score'] = (
        merged['dimension_1_score'] +
        merged['dimension_2_score'] +
        merged['dimension_3_score']
    ) / 3

    merged['total_tokens'] = merged['token_count_input'] + merged['token_count_output']

    # Encode categorical variables as numbers for SPSS
    style_map = {'minimal': 1, 'instruction': 2, 'interloquial': 3}
    category_map = {'app': 1, 'prose': 2, 'art': 3}

    merged['style_code'] = merged['style'].map(style_map)
    merged['category_code'] = merged['category'].map(category_map)

    # Select and order columns
    export_cols = [
        'participant_id', 'sequence_position',
        'category', 'category_code',
        'style', 'style_code',
        'dimension_1_score', 'dimension_2_score', 'dimension_3_score',
        'overall_score',
        'token_count_input', 'token_count_output', 'total_tokens',
        'iterations', 'rework_count',
        'created_at'
    ]

    export_df = merged[export_cols]

    output_file = f"{output_dir}/spss_data_{timestamp}.csv"
    export_df.to_csv(output_file, index=False)
    print(f"Exported SPSS-ready data to {output_file}")

    # Print codebook
    print("\nCodebook:")
    print("  style_code: 1=minimal, 2=instruction, 3=interloquial")
    print("  category_code: 1=app, 2=prose, 3=art")
    print("  dimension scores: 1-5 Likert scale")
    print("  overall_score: mean of 3 dimensions")

    return output_file


def anonymize_export(output_file: str = None):
    """
    Export anonymized data suitable for sharing.
    Removes email addresses and replaces participant IDs with sequential numbers.
    """
    if output_file is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = f"anonymized_data_{timestamp}.csv"

    responses = pd.DataFrame(get_responses())

    if len(responses) == 0:
        print("No responses to export")
        return None

    # Create anonymous participant mapping
    unique_participants = responses['participant_id'].unique()
    anon_map = {pid: f"P{i+1:03d}" for i, pid in enumerate(unique_participants)}

    responses['participant_id'] = responses['participant_id'].map(anon_map)

    # Remove any potentially identifying fields
    if 'output_id' in responses.columns:
        responses = responses.drop(columns=['output_id'])

    responses.to_csv(output_file, index=False)
    print(f"Exported anonymized data to {output_file}")
    print(f"  {len(unique_participants)} participants anonymized")

    return output_file


if __name__ == '__main__':
    import sys

    if len(sys.argv) > 1:
        command = sys.argv[1]
        if command == 'csv':
            export_to_csv()
        elif command == 'excel':
            export_to_excel()
        elif command == 'spss':
            export_for_spss()
        elif command == 'anon':
            anonymize_export()
        else:
            print(f"Unknown command: {command}")
            print("Usage: python export.py [csv|excel|spss|anon]")
    else:
        print("Exporting all formats...")
        export_to_csv()
        export_to_excel()
        export_for_spss()
        anonymize_export()
