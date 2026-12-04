import { social } from '@/lib/server/social';

/** GET /api/comments/counts -> { counts: { [clipId]: number } } for the reel buttons. */
export async function GET() {
  const counts = await social().commentCounts();
  return Response.json({ counts }, { headers: { 'Cache-Control': 'private, max-age=5' } });
}
