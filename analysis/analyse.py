"""
Interloquial Experiment - Statistical Analysis

This module performs statistical analysis on the experiment data to test
the hypothesis that interloquial prompting produces better results.
"""

import pandas as pd
import numpy as np
from scipy import stats
from scipy.stats import kruskal, mannwhitneyu
import matplotlib.pyplot as plt
import seaborn as sns
from connect import get_responses, get_outputs, get_participants

# Configure plotting
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# Constants
ART_OUTPUT_TOKENS_ESTIMATE = 1500  # Assumed constant for image generation (see Appendix C)


def load_data():
    """Load all data from the database into DataFrames."""
    responses = pd.DataFrame(get_responses())
    outputs = pd.DataFrame(get_outputs())
    participants = pd.DataFrame(get_participants())

    # Debug: show what we received
    print(f"Responses shape: {responses.shape}")
    print(f"Response columns: {list(responses.columns) if len(responses) > 0 else 'No data'}")

    if len(responses) == 0:
        print("WARNING: No responses found in database.")
        return responses, outputs, participants

    # Verify required columns exist
    required_cols = ['dimension_1_score', 'dimension_2_score', 'dimension_3_score']
    missing_cols = [col for col in required_cols if col not in responses.columns]
    if missing_cols:
        print(f"ERROR: Missing columns in responses: {missing_cols}")
        print(f"Available columns: {list(responses.columns)}")
        return responses, outputs, participants

    # Calculate overall score for each response
    responses['overall_score'] = (
        responses['dimension_1_score'] +
        responses['dimension_2_score'] +
        responses['dimension_3_score']
    ) / 3

    # Apply art output token estimate
    # For art outputs, token_count_output is set to the constant estimate
    if len(outputs) > 0 and 'category' in outputs.columns:
        outputs.loc[outputs['category'] == 'art', 'token_count_output'] = ART_OUTPUT_TOKENS_ESTIMATE

    return responses, outputs, participants


def descriptive_statistics(responses: pd.DataFrame) -> pd.DataFrame:
    """Calculate descriptive statistics by style and category."""
    stats_df = responses.groupby(['style', 'category']).agg({
        'dimension_1_score': ['mean', 'std', 'count'],
        'dimension_2_score': ['mean', 'std'],
        'dimension_3_score': ['mean', 'std'],
        'overall_score': ['mean', 'std']
    }).round(2)

    return stats_df


def overall_style_comparison(responses: pd.DataFrame) -> pd.DataFrame:
    """Compare overall scores across styles."""
    style_stats = responses.groupby('style').agg({
        'overall_score': ['mean', 'std', 'count', 'median'],
        'dimension_1_score': 'mean',
        'dimension_2_score': 'mean',
        'dimension_3_score': 'mean'
    }).round(2)

    return style_stats


def hypothesis_test(responses: pd.DataFrame) -> dict:
    """
    Perform statistical tests to evaluate the hypothesis.

    H0: Prompt style has no significant effect on output quality.
    H1: Interloquial prompting produces higher quality results.
    """
    results = {}

    # Get scores by style
    minimal = responses[responses['style'] == 'minimal']['overall_score']
    instruction = responses[responses['style'] == 'instruction']['overall_score']
    interloquial = responses[responses['style'] == 'interloquial']['overall_score']

    # Kruskal-Wallis test (non-parametric ANOVA)
    # Tests if there's any difference between groups
    h_stat, p_value = kruskal(minimal, instruction, interloquial)
    results['kruskal_wallis'] = {
        'h_statistic': round(h_stat, 4),
        'p_value': round(p_value, 4),
        'significant': p_value < 0.05
    }

    # Pairwise Mann-Whitney U tests
    # Compare interloquial to each other style
    _, p_min = mannwhitneyu(interloquial, minimal, alternative='greater')
    _, p_inst = mannwhitneyu(interloquial, instruction, alternative='greater')

    results['interloquial_vs_minimal'] = {
        'p_value': round(p_min, 4),
        'significant': p_min < 0.05,
        'effect': 'Interloquial > Minimal' if p_min < 0.05 else 'No significant difference'
    }

    results['interloquial_vs_instruction'] = {
        'p_value': round(p_inst, 4),
        'significant': p_inst < 0.05,
        'effect': 'Interloquial > Instruction' if p_inst < 0.05 else 'No significant difference'
    }

    # Effect sizes (Cohen's d approximation)
    def cohens_d(group1, group2):
        n1, n2 = len(group1), len(group2)
        var1, var2 = group1.var(), group2.var()
        pooled_std = np.sqrt(((n1-1)*var1 + (n2-1)*var2) / (n1+n2-2))
        return (group1.mean() - group2.mean()) / pooled_std

    results['effect_sizes'] = {
        'interloquial_vs_minimal': round(cohens_d(interloquial, minimal), 3),
        'interloquial_vs_instruction': round(cohens_d(interloquial, instruction), 3)
    }

    return results


def category_analysis(responses: pd.DataFrame) -> dict:
    """Analyse results by category (app, prose, art)."""
    results = {}

    for category in ['app', 'prose', 'art']:
        cat_data = responses[responses['category'] == category]

        minimal = cat_data[cat_data['style'] == 'minimal']['overall_score']
        instruction = cat_data[cat_data['style'] == 'instruction']['overall_score']
        interloquial = cat_data[cat_data['style'] == 'interloquial']['overall_score']

        h_stat, p_value = kruskal(minimal, instruction, interloquial)

        results[category] = {
            'n_responses': len(cat_data),
            'means': {
                'minimal': round(minimal.mean(), 2),
                'instruction': round(instruction.mean(), 2),
                'interloquial': round(interloquial.mean(), 2)
            },
            'kruskal_h': round(h_stat, 4),
            'p_value': round(p_value, 4),
            'significant': p_value < 0.05
        }

    return results


def plot_overall_comparison(responses: pd.DataFrame, save_path: str = None):
    """Create a box plot comparing overall scores by style."""
    fig, ax = plt.subplots(figsize=(10, 6))

    style_order = ['minimal', 'instruction', 'interloquial']
    sns.boxplot(
        data=responses,
        x='style',
        y='overall_score',
        order=style_order,
        palette=['#ef4444', '#3b82f6', '#22c55e'],
        ax=ax
    )

    ax.set_xlabel('Prompting Style', fontsize=12)
    ax.set_ylabel('Overall Quality Score', fontsize=12)
    ax.set_title('Quality Scores by Prompting Style', fontsize=14, fontweight='bold')
    ax.set_xticklabels(['Minimal', 'Instruction-heavy', 'Interloquial'])

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved plot to {save_path}")

    return fig


def plot_category_comparison(responses: pd.DataFrame, save_path: str = None):
    """Create a grouped bar chart comparing scores by style and category."""
    fig, ax = plt.subplots(figsize=(12, 6))

    # Calculate means
    means = responses.groupby(['category', 'style'])['overall_score'].mean().unstack()
    means = means[['minimal', 'instruction', 'interloquial']]
    means.index = ['App', 'Art', 'Prose']

    means.plot(
        kind='bar',
        ax=ax,
        color=['#ef4444', '#3b82f6', '#22c55e'],
        width=0.8
    )

    ax.set_xlabel('Category', fontsize=12)
    ax.set_ylabel('Mean Quality Score', fontsize=12)
    ax.set_title('Quality Scores by Category and Prompting Style', fontsize=14, fontweight='bold')
    ax.legend(['Minimal', 'Instruction-heavy', 'Interloquial'], loc='upper right')
    ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
    ax.set_ylim(1, 5)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved plot to {save_path}")

    return fig


def plot_efficiency_comparison(responses: pd.DataFrame, outputs: pd.DataFrame, save_path: str = None):
    """Create a bar chart comparing efficiency (quality per token) by style."""
    efficiency_results = token_efficiency_analysis(responses, outputs)

    if 'error' in efficiency_results:
        print(f"Cannot create efficiency plot: {efficiency_results['error']}")
        return None

    styles = ['minimal', 'instruction', 'interloquial']
    efficiencies = []
    qualities = []
    tokens = []

    for style in styles:
        data = efficiency_results.get(style, {})
        if 'error' not in data:
            efficiencies.append(data['efficiency'])
            qualities.append(data['mean_quality'])
            tokens.append(data['total_tokens'])
        else:
            efficiencies.append(0)
            qualities.append(0)
            tokens.append(0)

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    # Plot 1: Token usage
    axes[0].bar(styles, tokens, color=['#ef4444', '#3b82f6', '#22c55e'])
    axes[0].set_xlabel('Prompting Style')
    axes[0].set_ylabel('Total Tokens')
    axes[0].set_title('Token Usage by Style')
    axes[0].set_xticklabels(['Minimal', 'Instruction', 'Interloquial'])

    # Plot 2: Quality scores
    axes[1].bar(styles, qualities, color=['#ef4444', '#3b82f6', '#22c55e'])
    axes[1].set_xlabel('Prompting Style')
    axes[1].set_ylabel('Mean Quality Score')
    axes[1].set_title('Quality by Style')
    axes[1].set_xticklabels(['Minimal', 'Instruction', 'Interloquial'])
    axes[1].set_ylim(1, 5)

    # Plot 3: Efficiency
    axes[2].bar(styles, efficiencies, color=['#ef4444', '#3b82f6', '#22c55e'])
    axes[2].set_xlabel('Prompting Style')
    axes[2].set_ylabel('Quality per 1000 Tokens')
    axes[2].set_title('Efficiency by Style')
    axes[2].set_xticklabels(['Minimal', 'Instruction', 'Interloquial'])

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved plot to {save_path}")

    return fig


def token_efficiency_analysis(responses: pd.DataFrame, outputs: pd.DataFrame) -> dict:
    """
    Analyse efficiency: quality per token used.

    Efficiency = Mean Quality Score / Total Tokens (input + output)
    Higher efficiency = better quality for fewer tokens.
    """
    results = {}

    if len(outputs) == 0 or 'token_count_input' not in outputs.columns:
        return {'error': 'No token data available in outputs table'}

    # Calculate mean scores by style
    style_scores = responses.groupby('style')['overall_score'].mean()

    # Calculate total tokens by style
    for style in ['minimal', 'instruction', 'interloquial']:
        style_outputs = outputs[outputs['style'] == style]

        if len(style_outputs) == 0:
            results[style] = {'error': 'No output data'}
            continue

        total_input = style_outputs['token_count_input'].sum()
        total_output = style_outputs['token_count_output'].sum()
        total_tokens = total_input + total_output
        iterations = style_outputs['iterations'].sum()
        rework = style_outputs['rework_count'].sum()

        mean_score = style_scores.get(style, 0)

        # Efficiency: quality per 1000 tokens
        efficiency = (mean_score / total_tokens * 1000) if total_tokens > 0 else 0

        results[style] = {
            'token_count_input': int(total_input) if pd.notna(total_input) else 0,
            'token_count_output': int(total_output) if pd.notna(total_output) else 0,
            'total_tokens': int(total_tokens) if pd.notna(total_tokens) else 0,
            'iterations': int(iterations) if pd.notna(iterations) else 0,
            'rework_count': int(rework) if pd.notna(rework) else 0,
            'mean_quality': round(mean_score, 2),
            'efficiency': round(efficiency, 4)
        }

    return results


def generate_report(responses: pd.DataFrame, outputs: pd.DataFrame) -> str:
    """Generate a text report of the analysis."""
    report = []
    report.append("=" * 60)
    report.append("INTERLOQUIAL EXPERIMENT - ANALYSIS REPORT")
    report.append("=" * 60)
    report.append("")

    # Sample size
    n_responses = len(responses)
    n_participants = responses['participant_id'].nunique()
    report.append(f"Sample Size: {n_responses} responses from {n_participants} participants")
    report.append("")

    # Descriptive statistics
    report.append("-" * 60)
    report.append("DESCRIPTIVE STATISTICS (Overall Score)")
    report.append("-" * 60)
    stats = overall_style_comparison(responses)
    report.append(stats.to_string())
    report.append("")

    # Hypothesis test
    report.append("-" * 60)
    report.append("HYPOTHESIS TESTS")
    report.append("-" * 60)
    test_results = hypothesis_test(responses)

    report.append(f"\nKruskal-Wallis Test:")
    report.append(f"  H-statistic: {test_results['kruskal_wallis']['h_statistic']}")
    report.append(f"  p-value: {test_results['kruskal_wallis']['p_value']}")
    report.append(f"  Significant: {test_results['kruskal_wallis']['significant']}")

    report.append(f"\nInterloquial vs Minimal:")
    report.append(f"  p-value: {test_results['interloquial_vs_minimal']['p_value']}")
    report.append(f"  Result: {test_results['interloquial_vs_minimal']['effect']}")
    report.append(f"  Effect size (Cohen's d): {test_results['effect_sizes']['interloquial_vs_minimal']}")

    report.append(f"\nInterloquial vs Instruction:")
    report.append(f"  p-value: {test_results['interloquial_vs_instruction']['p_value']}")
    report.append(f"  Result: {test_results['interloquial_vs_instruction']['effect']}")
    report.append(f"  Effect size (Cohen's d): {test_results['effect_sizes']['interloquial_vs_instruction']}")

    # Category analysis
    report.append("")
    report.append("-" * 60)
    report.append("CATEGORY ANALYSIS")
    report.append("-" * 60)
    cat_results = category_analysis(responses)
    for category, data in cat_results.items():
        report.append(f"\n{category.upper()}:")
        report.append(f"  Responses: {data['n_responses']}")
        report.append(f"  Means: {data['means']}")
        report.append(f"  p-value: {data['p_value']}")
        report.append(f"  Significant: {data['significant']}")

    # Token efficiency analysis
    report.append("")
    report.append("-" * 60)
    report.append("TOKEN EFFICIENCY ANALYSIS")
    report.append("-" * 60)
    efficiency_results = token_efficiency_analysis(responses, outputs)

    if 'error' in efficiency_results:
        report.append(f"\n{efficiency_results['error']}")
    else:
        report.append("\nTokens used per style (across all 3 categories):")
        report.append("")
        report.append(f"{'Style':<15} {'Input':<10} {'Output':<10} {'Total':<10} {'Iters':<8} {'Rework':<8}")
        report.append("-" * 60)

        for style in ['minimal', 'instruction', 'interloquial']:
            data = efficiency_results.get(style, {})
            if 'error' in data:
                report.append(f"{style:<15} {data['error']}")
            else:
                report.append(f"{style:<15} {data['token_count_input']:<10} {data['token_count_output']:<10} {data['total_tokens']:<10} {data['iterations']:<8} {data['rework_count']:<8}")

        report.append("")
        report.append("Efficiency (Quality per 1000 tokens):")
        report.append("")
        report.append(f"{'Style':<15} {'Mean Quality':<15} {'Total Tokens':<15} {'Efficiency':<15}")
        report.append("-" * 60)

        for style in ['minimal', 'instruction', 'interloquial']:
            data = efficiency_results.get(style, {})
            if 'error' not in data:
                report.append(f"{style:<15} {data['mean_quality']:<15} {data['total_tokens']:<15} {data['efficiency']:<15}")

        # Find most efficient
        valid_styles = {k: v for k, v in efficiency_results.items() if 'error' not in v and v['efficiency'] > 0}
        if valid_styles:
            most_efficient = max(valid_styles, key=lambda x: valid_styles[x]['efficiency'])
            report.append(f"\nMost efficient style: {most_efficient.upper()}")
            report.append(f"(Highest quality-to-token ratio)")

    # Conclusion
    report.append("")
    report.append("-" * 60)
    report.append("CONCLUSION")
    report.append("-" * 60)

    if test_results['kruskal_wallis']['significant']:
        report.append("\nThere is a statistically significant difference between prompting styles.")
        if test_results['interloquial_vs_minimal']['significant'] and test_results['interloquial_vs_instruction']['significant']:
            report.append("Interloquial prompting produced significantly higher quality scores")
            report.append("than both Minimal and Instruction-heavy prompting.")
            report.append("\n** H1 is SUPPORTED - we can reject H0 **")
        elif test_results['interloquial_vs_minimal']['significant']:
            report.append("Interloquial prompting produced significantly higher quality scores")
            report.append("than Minimal prompting, but not significantly higher than Instruction-heavy.")
            report.append("\n** H1 is PARTIALLY SUPPORTED **")
        else:
            report.append("The differences do not clearly favor Interloquial prompting.")
            report.append("\n** H1 is NOT SUPPORTED - we cannot reject H0 **")
    else:
        report.append("\nNo statistically significant difference was found between prompting styles.")
        report.append("\n** H1 is NOT SUPPORTED - we cannot reject H0 **")

    report.append("")
    report.append("=" * 60)

    return "\n".join(report)


def main():
    """Run the complete analysis."""
    print("Loading data from database...")
    responses, outputs, participants = load_data()

    if len(responses) == 0:
        print("No responses found in database. Exiting.")
        print("\nTo test, you need to complete at least one full experiment run.")
        print("Visit your GitHub Pages site and submit ratings for all 9 outputs.")
        return

    if 'overall_score' not in responses.columns:
        print("Could not calculate overall scores. Check data integrity.")
        return

    print(f"Loaded {len(responses)} responses from {len(participants)} participants")
    print("")

    # Generate and print report
    report = generate_report(responses, outputs)
    print(report)

    # Save report
    with open('analysis_report.txt', 'w') as f:
        f.write(report)
    print("\nReport saved to analysis_report.txt")

    # Generate plots
    plot_overall_comparison(responses, 'overall_comparison.png')
    plot_category_comparison(responses, 'category_comparison.png')
    plot_efficiency_comparison(responses, outputs, 'efficiency_comparison.png')
    print("Plots saved.")


if __name__ == '__main__':
    main()
