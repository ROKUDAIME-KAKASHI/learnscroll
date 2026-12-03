'use client';

import { useEffect, useState } from 'react';

export interface PersonStats {
  key?: string;
  name: string;
  requests: number;
  published: number;
  collabsStarted: number;
  collabsJoined: number;
  contributions: number;
  collabVideos: number;
}

const EMPTY = (name: string): PersonStats => ({
  name,
  requests: 0,
  published: 0,
  collabsStarted: 0,
  collabsJoined: 0,
  contributions: 0,
  collabVideos: 0,
});

/** Creation and collaboration numbers for one account (guests have none). */
export function usePersonStats(accountId: string | undefined, name = ''): PersonStats {
  const [stats, setStats] = useState<PersonStats>(() => EMPTY(name));
  useEffect(() => {
    if (!accountId) return;
    let cancelled = false;
    fetch(`/api/people?id=${encodeURIComponent(accountId)}`)
      .then((r) => (r.ok ? r.json() : null))
      .then((d: { person?: PersonStats } | null) => {
        if (!cancelled && d?.person) setStats(d.person);
      })
      .catch(() => {});
    return () => {
      cancelled = true;
    };
  }, [accountId]);
  return stats;
}

/** Everyone's numbers, for creator lists and rankings. */
export function usePeople(): PersonStats[] {
  const [people, setPeople] = useState<PersonStats[]>([]);
  useEffect(() => {
    let cancelled = false;
    fetch('/api/people')
      .then((r) => (r.ok ? r.json() : null))
      .then((d: { people?: PersonStats[] } | null) => {
        if (!cancelled && d?.people) setPeople(d.people);
      })
      .catch(() => {});
    return () => {
      cancelled = true;
    };
  }, []);
  return people;
}
