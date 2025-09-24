import { supabase } from '../lib/supabase';

export async function getProjectTasks(projectId) {
  const { data, error } = await supabase
    .from('project_tasks')
    .select('*')
    .eq('project_id', projectId)
    .order('start_date', { ascending: true });

  if (error) throw error;
  return data ?? [];
}
