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
const SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZhZnFrZnZoa2JtZXVocG5reWRiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjgwNjYxMzAsImV4cCI6MjA4MzY0MjEzMH0.304QMNxVLVWvwPVFoTXAswlHRQ27o4bxNi2E64t5Eys';

// Check if Supabase is configured
const isConfigured = SUPABASE_URL !== 'YOUR_SUPABASE_URL' && SUPABASE_ANON_KEY !== 'YOUR_SUPABASE_ANON_KEY';

// Initialize Supabase client (only if configured)
let supabaseClient = null;
let supabaseReady = null; // Promise that resolves when client is ready

if (isConfigured) {
    // Load Supabase from CDN
    supabaseReady = new Promise((resolve, reject) => {
        const script = document.createElement('script');
        script.src = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2';
        script.onload = function() {
            try {
                supabaseClient = supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);
                console.log('Supabase client initialized successfully');
                resolve(true);
            } catch (e) {
                console.error('Failed to create Supabase client:', e);
                reject(e);
            }
        };
        script.onerror = function() {
            console.error('Failed to load Supabase SDK from CDN');
            reject(new Error('Failed to load Supabase SDK'));
        };
        document.head.appendChild(script);
    });
} else {
    console.log('Supabase not configured. Running in local-only mode.');
    console.log('Data will be stored in sessionStorage only.');
    supabaseReady = Promise.resolve(false);
}

/**
 * Helper function to check if Supabase is available
 */
function isSupabaseReady() {
    return supabaseClient !== null;
}

/**
 * Wait for Supabase to be ready (with timeout)
 */
async function waitForSupabase(timeoutMs = 5000) {
    if (!supabaseReady) return false;
    try {
        const timeout = new Promise((_, reject) =>
            setTimeout(() => reject(new Error('Timeout')), timeoutMs)
        );
        await Promise.race([supabaseReady, timeout]);
        return isSupabaseReady();
    } catch (e) {
        console.log('Supabase not available:', e.message);
        return false;
    }
}

/**
 * Save participant to database
 */
async function saveParticipant(participantData) {
    // Wait for Supabase to be ready
    const ready = await waitForSupabase();
    if (!ready) {
        console.log('Supabase not ready, storing locally only');
        return { data: null, error: 'Not configured' };
    }

    try {
        const { data, error } = await supabaseClient
            .from('participants')
            .insert([participantData])
            .select()
            .single();

        if (error) {
            console.error('Supabase error saving participant:', error);
        } else {
            console.log('Participant saved to Supabase:', data.id);
        }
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
    // Wait for Supabase to be ready
    const ready = await waitForSupabase();
    if (!ready) {
        console.log('Supabase not ready, storing locally only');
        return { data: null, error: 'Not configured' };
    }

    try {
        const { data, error } = await supabaseClient
            .from('responses')
            .insert([responseData])
            .select()
            .single();

        if (error) {
            console.error('Supabase error saving response:', error);
        } else {
            console.log('Response saved to Supabase');
        }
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
