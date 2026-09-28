import type { Journey } from '@/data/journeyData';

export function buildWhatsAppLink(journey: Journey): string {
  const docLines = journey.documents.map(
    (d) => `☐ ${d.name}${d.optional ? ' (optional)' : ''}`
  );

  const applyStep = journey.steps.find(
    (s) => (s.detail as { applicationUrl?: string }).applicationUrl
  );
  const applyUrl =
    (applyStep?.detail as { applicationUrl?: string } | undefined)?.applicationUrl ??
    journey.sources[0]?.url;

  const lines = [
    `*${journey.title}*`,
    '',
    'Documents to keep ready:',
    ...docLines,
    ...(applyUrl ? ['', `Official link: ${applyUrl}`] : []),
    '',
    'Please confirm details on the official portal. Mapped with Humsafar.',
  ];

  return `https://wa.me/?text=${encodeURIComponent(lines.join('\n'))}`;
}