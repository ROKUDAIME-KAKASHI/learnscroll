import { getStore } from '@/lib/server/store';
import { peopleStats } from '@/lib/server/requests';
import { accountIdForName, nameKey, social } from '@/lib/server/social';

/**
 * GET /api/people?id=u_...    -> one account's numbers
 * GET /api/people            -> creation and collaboration stats for everyone who has requested or contributed
 * GET /api/people?name=Riya  -> just that person (zeros if they haven't done anything yet)
 */
export async function GET(request: Request) {
  const params = new URL(request.url).searchParams;
  const id = params.get('id')?.trim();
  const name = params.get('name')?.trim() ?? '';
  const stats = peopleStats(await getStore().listRequests());
  if (id || name) {
    const key = id || `name:${name.toLowerCase()}`;
    const me = stats.find((s) => s.key === key);
    // account id (only for people who have one) and follower count; never anything private
    const accountId = !id && name ? await accountIdForName(name) : null;
    const followers = name ? await social().followerCount([...(accountId ? [accountId] : []), nameKey(name)]).catch(() => 0) : undefined;
    return Response.json({
      accountId: accountId ?? undefined,
      followers,
      person: me ?? { key, name, requests: 0, published: 0, collabsStarted: 0, collabsJoined: 0, contributions: 0, collabVideos: 0 },
    });
  }
  return Response.json({ people: stats });
}
