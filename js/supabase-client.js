/**
 * Supabase Client Configuration
 *
 * To enable database functionality:
 * 1. Create a Supabase project at https://supabase.com
 * 2. Replace the placeholder values below with your project credentials
 * 3. Run the SQL schema (see analysis/schema.sql)
 */

// Configuration - Replace these with your Supabase credentials
const SUPABASE_URL = 'https://vafqkfvhkbmeuhpnkydb.supabase.co';
const SUPABASE_ANON_KEY = 'sb_publishable_a_I26rHDn2MhjiEKCRy32A_PvEat66u';

// Check if Supabase is configured
const isConfigured = SUPABASE_URL !== 'sb_publishable_a_I26rHDn2MhjiEKCRy32A_PvEat66u' && SUPABASE_ANON_KEY !== 'YOUR_SUPABASE_ANON_KEY';

// Initialize Supabase client (only if configured)
let supabaseClient = null;

if (isConfigured) {
    // Load Supabase from CDN
    const script = document.createElement('script');
    script.src = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2';
    script.onload = function() {
        supabaseClient = supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);
        console.log('Supabase client initialized');
    };
    document.head.appendChild(script);
} else {
    console.log('Supabase not configured. Running in local-only mode.');
    console.log('Data will be stored in sessionStorage only.');
}

/**
 * Helper function to check if Supabase is available
 */
function isSupabaseReady() {
    return supabaseClient !== null;
}

/**
 * Save participant to database
 */
async function saveParticipant(participantData) {
    if (!isSupabaseReady()) {
        console.log('Supabase not ready, storing locally');
        return { data: null, error: 'Not configured' };
    }

    try {
        const { data, error } = await supabaseClient
            .from('participants')
            .insert([participantData])
            .select()
            .single();

        return { data, error };
    } catch (e) {
        console.error('Error saving participant:', e);
        return { data: null, error: e.message };
    }
}

/**
 * Save response to database
 */
async function saveResponse(responseData) {
    if (!isSupabaseReady()) {
        console.log('Supabase not ready, storing locally');
        return { data: null, error: 'Not configured' };
    }

    try {
        const { data, error } = await supabaseClient
            .from('responses')
            .insert([responseData])
            .select()
            .single();

        return { data, error };
    } catch (e) {
        console.error('Error saving response:', e);
        return { data: null, error: e.message };
    }
}

/**
 * Update participant completion status
 */
async function updateParticipantCompletion(participantId) {
    if (!isSupabaseReady()) {
        return { data: null, error: 'Not configured' };
    }

    try {
        const { data, error } = await supabaseClient
            .from('participants')
            .update({ completed_at: new Date().toISOString() })
            .eq('id', participantId)
            .select()
            .single();

        return { data, error };
    } catch (e) {
        console.error('Error updating participant:', e);
        return { data: null, error: e.message };
    }
}
