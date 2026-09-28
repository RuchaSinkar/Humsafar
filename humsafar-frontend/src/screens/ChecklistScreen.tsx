// import { useState } from 'react';
// import { ArrowRight, Check, Info, ExternalLink, AlertTriangle, ShieldCheck } from 'lucide-react';
// import { AppHeader } from '@/components/Brand';
// import { RouteBackdrop } from '@/components/RouteBackdrop';
// import { useInView } from '@/lib/useInView';
// import type { Document, Journey } from '@/data/journeyData';
// import { useLanguage } from '@/i18n/LanguageContext';
// import { translateContent } from '@/i18n/contentTranslations';
// import { buildWhatsAppLink } from '@/lib/share';

// interface ChecklistScreenProps {
//   journey: Journey;
//   onStart: () => void;
//   onBack: () => void;
//   checkedDocs: Record<string, boolean>;
//   setCheckedDocs: (checked: Record<string, boolean>) => void;
// }

// export function ChecklistScreen({ journey, onStart, onBack, checkedDocs, setCheckedDocs }: ChecklistScreenProps) {
//   const { language, t } = useLanguage();
//   const [expandedDoc, setExpandedDoc] = useState<string | null>(null);
//   const { ref: listRef, isInView: listInView } = useInView({ threshold: 0.08 });
//   const checkedCount = journey.documents.filter((document) => checkedDocs[document.id]).length;
//   const totalCount = journey.documents.length;
//   const mandatoryDocs = journey.documents.filter((document) => !document.optional);
//   const mandatoryChecked = mandatoryDocs.filter((document) => checkedDocs[document.id]).length;
//   const allMandatoryReady = mandatoryChecked === mandatoryDocs.length;
//   const progressPct = totalCount > 0 ? Math.round((checkedCount / totalCount) * 100) : 100;
//   const toggleDoc = (id: string) => setCheckedDocs({ ...checkedDocs, [id]: !checkedDocs[id] });

//   return (
//     <div className="paper-bg relative min-h-screen overflow-hidden">
//       <RouteBackdrop />
//       <AppHeader onBack={onBack} />
//       <main className="relative z-10 px-6 pb-20 pt-6 sm:px-10">
//         <div className="mx-auto max-w-3xl">
//           <div className="anim-enter flex items-end justify-between gap-6">
//             <div>
//               <p className="text-[11px] font-bold uppercase tracking-[0.28em] text-ink-400 dark:text-ink-300">{t.packingList}</p>
//               <h1 className="mt-2 font-display text-4xl font-extrabold tracking-[-0.04em] text-ink-800 sm:text-5xl dark:text-cream-50">
//                 {t.packBefore}<br /><span className="font-light text-saffron-500">{t.youGo}</span>
//               </h1>
//               <p className="mt-4 max-w-md text-ink-500 dark:text-ink-300">{t.gatherTheseFor} <span className="font-semibold text-ink-700 dark:text-cream-50">{translateContent(journey.title, language)}</span></p>
//             </div>
//             <div className="text-right"><p className="font-display text-5xl font-extrabold tracking-tighter text-saffron-500">{progressPct}%</p><p className="text-[10px] uppercase tracking-[0.18em] text-ink-400">{checkedCount}/{totalCount} {t.packed}</p></div>
//           </div>
//           <div className="anim-d1 mt-6">
//             <div className="h-[3px] bg-ink-200 dark:bg-ink-700"><div className="h-full bg-ink-800 transition-all duration-300 dark:bg-saffron-400" style={{ width: `${progressPct}%` }} /></div>
//             {!allMandatoryReady && <p className="mt-3 flex items-center gap-2 text-sm text-saffron-700 dark:text-saffron-400"><AlertTriangle size={14} />{mandatoryDocs.length - mandatoryChecked} {t.mandatoryDocumentsNeeded}</p>}
//             {allMandatoryReady && <p className="mt-3 flex items-center gap-2 text-sm text-teal-700 dark:text-teal-300"><ShieldCheck size={14} />{t.allMandatoryReady}</p>}
//           </div>
//           <div ref={listRef} className="mt-8 border-t-2 border-ink-800 dark:border-ink-200">
//             {journey.documents.map((document, index) => <DocumentItem key={document.id} doc={document} checked={!!checkedDocs[document.id]} expanded={expandedDoc === document.id} onToggle={() => toggleDoc(document.id)} onExpand={() => setExpandedDoc(expandedDoc === document.id ? null : document.id)} isRevealed={listInView} staggerDelay={Math.min(index, 5) * 50} />)}
//           </div>
//           <button onClick={onStart} disabled={!allMandatoryReady} className="btn-stamp mt-8 w-full">{allMandatoryReady ? <>{t.readyStartJourney}<ArrowRight size={18} /></> : t.gatherMandatoryFirst}</button>
//           {allMandatoryReady && <p className="mt-3 text-center text-sm text-ink-400 dark:text-ink-300">{t.optionalDuringJourney}</p>}
//           <a
//             href={buildWhatsAppLink(journey)}
//             target="_blank"
//             rel="noopener noreferrer"
//             className="mt-4 flex w-full items-center justify-center gap-2 border-2 border-ink-800 px-4 py-3 font-heading text-sm font-bold uppercase tracking-wider text-ink-800 transition-colors hover:bg-cream-100 dark:border-ink-200 dark:text-cream-50 dark:hover:bg-ink-800"
//           >
//             <MessageCircle size={16} strokeWidth={2} />
//             Send checklist to WhatsApp
//           </a>
//         </div>
//       </main>
//     </div>
//   );
// }

// function DocumentItem({ doc, checked, expanded, onToggle, onExpand, isRevealed, staggerDelay }: { doc: Document; checked: boolean; expanded: boolean; onToggle: () => void; onExpand: () => void; isRevealed: boolean; staggerDelay: number }) {
//   const { language, t } = useLanguage();
//   return (
//     <div className={`reveal-item border-b border-ink-200 dark:border-ink-600 ${isRevealed ? 'is-revealed' : ''}`} style={{ transitionDelay: `${staggerDelay}ms` }}>
//       <div className="flex items-start gap-4 py-4">
//         <button onClick={onToggle} aria-label={`${checked ? t.markIncomplete : t.markPacked}: ${doc.name}`} className={`mt-0.5 flex h-6 w-6 shrink-0 items-center justify-center border-2 transition-transform duration-150 active:scale-90 ${checked ? 'border-teal-700 bg-teal-600 text-white dark:border-teal-300 dark:bg-teal-500' : 'border-ink-400 bg-transparent text-transparent hover:border-saffron-500'}`}>{checked && <Check size={14} strokeWidth={3} />}</button>
//         <button onClick={onExpand} className="group min-w-0 flex-1 text-left"><div className="flex items-baseline gap-2"><h3 className={`font-heading font-semibold transition-colors ${checked ? 'text-ink-400 line-through dark:text-ink-400' : 'text-ink-800 group-hover:text-saffron-600 dark:text-cream-50 dark:group-hover:text-saffron-400'}`}>{translateContent(doc.name, language)}</h3>{doc.optional && <span className="text-[10px] font-bold uppercase tracking-wider text-ink-400">{t.optional}</span>}</div><p className="mt-0.5 text-sm text-ink-400 dark:text-ink-300">{translateContent(doc.description, language)}</p></button>
//         <button onClick={onExpand} className="shrink-0 p-1 text-ink-300 transition-colors hover:text-saffron-500" title={t.whyNeedThis} aria-label={t.viewWhyRequired}><Info size={16} strokeWidth={1.75} /></button>
//       </div>
//       {expanded && <div className="anim-enter pb-4 pl-10"><p className="text-[10px] font-bold uppercase tracking-[0.18em] text-ink-400">{t.whyNeedThis}</p><p className="mt-1 text-sm text-ink-600 dark:text-ink-200">{t.requiredFor} <span className="font-semibold">{t.stop} {doc.requiredForStep}</span>.</p><div className="mt-3 flex items-center gap-2 text-xs text-ink-500 dark:text-ink-300"><ShieldCheck size={12} className="text-teal-700 dark:text-teal-300" /><span className="font-semibold text-ink-700 dark:text-ink-100">{doc.source.name}</span><a href={doc.source.url} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-1 text-teal-700 hover:underline dark:text-teal-300">{doc.source.domain}<ExternalLink size={10} /></a><span className="ml-auto">{doc.source.lastVerified}</span></div></div>}
//     </div>
//   );
// }






import { useState } from 'react';
import { ArrowRight, Check, Info, ExternalLink, AlertTriangle, ShieldCheck, MessageCircle } from 'lucide-react';
import { AppHeader } from '@/components/Brand';
import { RouteBackdrop } from '@/components/RouteBackdrop';
import { useInView } from '@/lib/useInView';
import type { Document, Journey } from '@/data/journeyData';
import { useLanguage } from '@/i18n/LanguageContext';
import { translateContent } from '@/i18n/contentTranslations';
import { buildWhatsAppLink } from '@/lib/share';

interface ChecklistScreenProps {
  journey: Journey;
  onStart: () => void;
  onBack: () => void;
  checkedDocs: Record<string, boolean>;
  setCheckedDocs: (checked: Record<string, boolean>) => void;
}

export function ChecklistScreen({ journey, onStart, onBack, checkedDocs, setCheckedDocs }: ChecklistScreenProps) {
  const { language, t } = useLanguage();
  const [expandedDoc, setExpandedDoc] = useState<string | null>(null);
  const { ref: listRef, isInView: listInView } = useInView({ threshold: 0.08 });
  const checkedCount = journey.documents.filter((document) => checkedDocs[document.id]).length;
  const totalCount = journey.documents.length;
  const mandatoryDocs = journey.documents.filter((document) => !document.optional);
  const mandatoryChecked = mandatoryDocs.filter((document) => checkedDocs[document.id]).length;
  const allMandatoryReady = mandatoryChecked === mandatoryDocs.length;
  const progressPct = totalCount > 0 ? Math.round((checkedCount / totalCount) * 100) : 100;
  const toggleDoc = (id: string) => setCheckedDocs({ ...checkedDocs, [id]: !checkedDocs[id] });

  return (
    <div className="paper-bg relative min-h-screen overflow-hidden">
      <RouteBackdrop />
      <AppHeader onBack={onBack} />
      <main className="relative z-10 px-6 pb-20 pt-6 sm:px-10">
        <div className="mx-auto max-w-3xl">
          <div className="anim-enter flex items-end justify-between gap-6">
            <div>
              <p className="text-[11px] font-bold uppercase tracking-[0.28em] text-ink-400 dark:text-ink-300">{t.packingList}</p>
              <h1 className="mt-2 font-display text-4xl font-extrabold tracking-[-0.04em] text-ink-800 sm:text-5xl dark:text-cream-50">
                {t.packBefore}<br /><span className="font-light text-saffron-500">{t.youGo}</span>
              </h1>
              <p className="mt-4 max-w-md text-ink-500 dark:text-ink-300">{t.gatherTheseFor} <span className="font-semibold text-ink-700 dark:text-cream-50">{translateContent(journey.title, language)}</span></p>
            </div>
            <div className="text-right"><p className="font-display text-5xl font-extrabold tracking-tighter text-saffron-500">{progressPct}%</p><p className="text-[10px] uppercase tracking-[0.18em] text-ink-400">{checkedCount}/{totalCount} {t.packed}</p></div>
          </div>
          <div className="anim-d1 mt-6">
            <div className="h-[3px] bg-ink-200 dark:bg-ink-700"><div className="h-full bg-ink-800 transition-all duration-300 dark:bg-saffron-400" style={{ width: `${progressPct}%` }} /></div>
            {!allMandatoryReady && <p className="mt-3 flex items-center gap-2 text-sm text-saffron-700 dark:text-saffron-400"><AlertTriangle size={14} />{mandatoryDocs.length - mandatoryChecked} {t.mandatoryDocumentsNeeded}</p>}
            {allMandatoryReady && <p className="mt-3 flex items-center gap-2 text-sm text-teal-700 dark:text-teal-300"><ShieldCheck size={14} />{t.allMandatoryReady}</p>}
          </div>
          <div ref={listRef} className="mt-8 border-t-2 border-ink-800 dark:border-ink-200">
            {journey.documents.map((document, index) => <DocumentItem key={document.id} doc={document} checked={!!checkedDocs[document.id]} expanded={expandedDoc === document.id} onToggle={() => toggleDoc(document.id)} onExpand={() => setExpandedDoc(expandedDoc === document.id ? null : document.id)} isRevealed={listInView} staggerDelay={Math.min(index, 5) * 50} />)}
          </div>
          <button onClick={onStart} disabled={!allMandatoryReady} className="btn-stamp mt-8 w-full">{allMandatoryReady ? <>{t.readyStartJourney}<ArrowRight size={18} /></> : t.gatherMandatoryFirst}</button>
          {allMandatoryReady && <p className="mt-3 text-center text-sm text-ink-400 dark:text-ink-300">{t.optionalDuringJourney}</p>}

          <a
            href={buildWhatsAppLink(journey)}
            target="_blank"
            rel="noopener noreferrer"
            className="mt-4 flex w-full items-center justify-center gap-2 border-2 border-ink-800 px-4 py-3 font-heading text-sm font-bold uppercase tracking-wider text-ink-800 transition-colors hover:bg-cream-100 dark:border-ink-200 dark:text-cream-50 dark:hover:bg-ink-800"
          >
            <MessageCircle size={16} strokeWidth={2} />
            Send checklist to WhatsApp
          </a>
        </div>
      </main>
    </div>
  );
}

function DocumentItem({ doc, checked, expanded, onToggle, onExpand, isRevealed, staggerDelay }: { doc: Document; checked: boolean; expanded: boolean; onToggle: () => void; onExpand: () => void; isRevealed: boolean; staggerDelay: number }) {
  const { language, t } = useLanguage();
  return (
    <div className={`reveal-item border-b border-ink-200 dark:border-ink-600 ${isRevealed ? 'is-revealed' : ''}`} style={{ transitionDelay: `${staggerDelay}ms` }}>
      <div className="flex items-start gap-4 py-4">
        <button onClick={onToggle} aria-label={`${checked ? t.markIncomplete : t.markPacked}: ${doc.name}`} className={`mt-0.5 flex h-6 w-6 shrink-0 items-center justify-center border-2 transition-transform duration-150 active:scale-90 ${checked ? 'border-teal-700 bg-teal-600 text-white dark:border-teal-300 dark:bg-teal-500' : 'border-ink-400 bg-transparent text-transparent hover:border-saffron-500'}`}>{checked && <Check size={14} strokeWidth={3} />}</button>
        <button onClick={onExpand} className="group min-w-0 flex-1 text-left"><div className="flex items-baseline gap-2"><h3 className={`font-heading font-semibold transition-colors ${checked ? 'text-ink-400 line-through dark:text-ink-400' : 'text-ink-800 group-hover:text-saffron-600 dark:text-cream-50 dark:group-hover:text-saffron-400'}`}>{translateContent(doc.name, language)}</h3>{doc.optional && <span className="text-[10px] font-bold uppercase tracking-wider text-ink-400">{t.optional}</span>}</div><p className="mt-0.5 text-sm text-ink-400 dark:text-ink-300">{translateContent(doc.description, language)}</p></button>
        <button onClick={onExpand} className="shrink-0 p-1 text-ink-300 transition-colors hover:text-saffron-500" title={t.whyNeedThis} aria-label={t.viewWhyRequired}><Info size={16} strokeWidth={1.75} /></button>
      </div>
      {expanded && <div className="anim-enter pb-4 pl-10"><p className="text-[10px] font-bold uppercase tracking-[0.18em] text-ink-400">{t.whyNeedThis}</p><p className="mt-1 text-sm text-ink-600 dark:text-ink-200">{t.requiredFor} <span className="font-semibold">{t.stop} {doc.requiredForStep}</span>.</p><div className="mt-3 flex items-center gap-2 text-xs text-ink-500 dark:text-ink-300"><ShieldCheck size={12} className="text-teal-700 dark:text-teal-300" /><span className="font-semibold text-ink-700 dark:text-ink-100">{doc.source.name}</span><a href={doc.source.url} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-1 text-teal-700 hover:underline dark:text-teal-300">{doc.source.domain}<ExternalLink size={10} /></a><span className="ml-auto">{doc.source.lastVerified}</span></div></div>}
    </div>
  );
}