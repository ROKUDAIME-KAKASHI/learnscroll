'use client';

import { useSyncExternalStore } from 'react';
import { useApp } from '@/lib/store';

const subscribe = () => () => {};
const isLocalHost = () => ['localhost', '127.0.0.1', '[::1]'].includes(window.location.hostname);

/** Show the Admin link only to admins, or on a local machine (where the admin page is open). The server snapshot is false, so there is no hydration mismatch. */
export function useShowAdminLink(): boolean {
  const { state } = useApp();
  const local = useSyncExternalStore(subscribe, isLocalHost, () => false);
  return Boolean(state.user?.isAdmin) || local;
}
