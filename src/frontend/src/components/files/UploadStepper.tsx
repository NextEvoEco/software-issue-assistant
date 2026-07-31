import type { QueueItem } from '../../types/files';
import styles from './UploadStepper.module.css';

const STAGES = ['upload', 'parsing', 'indexing', 'ready'] as const;

function stageState(item: QueueItem, stage: (typeof STAGES)[number]): 'done' | 'active' | 'pending' | 'ready' {
  if (item.stage === 'error') {
    const index = STAGES.indexOf(stage);
    const activeIndex = STAGES.indexOf('upload');
    if (index < activeIndex) return 'done';
    if (index === activeIndex) return 'active';
    return 'pending';
  }
  if (item.stage === 'ready' && stage === 'ready') return 'ready';
  const currentIndex = STAGES.indexOf(item.stage === 'ready' ? 'ready' : item.stage);
  const stageIndex = STAGES.indexOf(stage);
  if (stageIndex < currentIndex) return 'done';
  if (stageIndex === currentIndex) return stage === 'ready' && item.stage === 'ready' ? 'ready' : 'active';
  return 'pending';
}

export function UploadStepper({ item }: { item: QueueItem }) {
  return (
    <ol className={styles.stepper}>
      {STAGES.map((stage) => {
        const state = stageState(item, stage);
        return (
          <li key={stage} className={styles.step} data-state={state}>
            <span className={styles.circle} aria-hidden="true" />
            <span className={styles.label}>{stage}</span>
            {state === 'active' && stage === 'upload' ? (
              <span className={styles.progress}>{item.progress}%</span>
            ) : null}
            {state === 'active' && stage !== 'upload' ? <span className={styles.spinner} aria-hidden="true" /> : null}
          </li>
        );
      })}
    </ol>
  );
}
