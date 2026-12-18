import type { Quiz } from '@/types/learnscroll';

/**
 * Where a quiz's correct answer sits. Quizzes are written with the answer wherever the author put it
 * (usually second), which learners pick up on, so every quiz is re-laid out with the answer at a
 * position taken from a hash of its id: spread evenly over A-D, and the same on every device and visit
 * (so saved answers and "mastered" still line up). The other options keep their order.
 */
export function placeAnswer<T extends Quiz>(quiz: T): T {
  const n = quiz.options.length;
  const from = quiz.correctOptionIndex;
  if (n < 2 || from < 0 || from >= n) return quiz;
  let h = 2166136261;
  for (let i = 0; i < quiz.id.length; i++) h = Math.imul(h ^ quiz.id.charCodeAt(i), 16777619);
  const to = (h >>> 0) % n;
  if (to === from) return quiz;
  const rest = quiz.options.filter((_, i) => i !== from);
  const options = [...rest.slice(0, to), quiz.options[from], ...rest.slice(to)] as T['options'];
  return { ...quiz, options, correctOptionIndex: to };
}
