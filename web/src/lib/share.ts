/** Share a person's profile link. Returns a toast message, or null if the sheet handled it. */
export async function shareProfileLink(name: string): Promise<string | null> {
  const url = `${window.location.origin}/?u=${encodeURIComponent(name)}`;
  try {
    if (navigator.share) {
      await navigator.share({ title: `${name} on LearnScroll`, url });
      return null;
    }
    await navigator.clipboard.writeText(url);
    return 'Profile link copied';
  } catch {
    return null; // cancelled
  }
}

/** Share a reel link with the system share sheet, or copy it. Returns a toast message, or null if the sheet handled it. */
export async function shareClip(clip: { id: string; title: string }): Promise<string | null> {
  const url = `${window.location.origin}/?clip=${clip.id}`;
  try {
    if (navigator.share) {
      await navigator.share({ title: clip.title, url });
      return null;
    }
    await navigator.clipboard.writeText(url);
    return 'Link copied';
  } catch {
    return null; // cancelled
  }
}
