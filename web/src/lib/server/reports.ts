import 'server-only';
import { getStore } from '@/lib/server/store';

export interface ServerReport {
  id: string;
  clipId: string;
  reason: string;
  notes?: string;
  at: string;
  resolvedAt?: string;
  resolution?: 'dismissed' | 'hidden';
}

const REPORTS_KEY = 'reports';
const MAX_REPORTS = 500;

export async function listReports(): Promise<ServerReport[]> {
  const v = await getStore().getKv<ServerReport[]>(REPORTS_KEY).catch(() => null);
  return Array.isArray(v) ? v : [];
}

export async function saveReports(list: ServerReport[]): Promise<void> {
  await getStore().setKv(REPORTS_KEY, list.slice(0, MAX_REPORTS));
}
