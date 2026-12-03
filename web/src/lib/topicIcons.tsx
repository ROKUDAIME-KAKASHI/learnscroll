import React from 'react';
import {
  BarChart2,
  Brain,
  Briefcase,
  Brush,
  Car,
  Code2,
  Cpu,
  HeartPulse,
  Landmark,
  MessageSquare,
  Orbit,
  Palette,
  PenTool,
  Rocket,
  Sigma,
  Sparkles,
  Timer,
  Wallet,
  type LucideIcon,
} from 'lucide-react';

const ICONS: Record<string, LucideIcon> = {
  BarChart2, Brain, Briefcase, Brush, Car, Code2, Cpu, HeartPulse, Landmark, MessageSquare,
  Orbit, Palette, PenTool, Rocket, Sigma, Sparkles, Timer, Wallet,
};

/** Render a topic's lucide icon by name (falls back to Sparkles). */
export function TopicIcon({ name, className = 'h-4 w-4' }: { name: string; className?: string }) {
  const Icon = ICONS[name] ?? Sparkles;
  return <Icon className={className} aria-hidden="true" />;
}
