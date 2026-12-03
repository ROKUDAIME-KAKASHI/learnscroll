import { getStore } from '@/lib/server/store';
import { peopleStats } from '@/lib/server/requests';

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
    return Response.json({
      person: me ?? { key, name, requests: 0, published: 0, collabsStarted: 0, collabsJoined: 0, contributions: 0, collabVideos: 0 },
    });
  }
  return Response.json({ people: stats });
}
