export interface ReattachDeps {
  tabs: Map<number, unknown>;
  pendingReattach: Map<number, () => void>;
  setBadge: (tabId: number, kind: string) => void;
  detachTab: (tabId: number, reason: string) => void | Promise<void>;
  ensureRelayConnection: () => Promise<void>;
  attachTab: (tabId: number, opts?: unknown) => Promise<unknown>;
  tabEvents: {
    onUpdated: {
      addListener: (fn: (...args: unknown[]) => void) => void;
      removeListener: (fn: (...args: unknown[]) => void) => void;
    };
    onRemoved: {
      addListener: (fn: (...args: unknown[]) => void) => void;
      removeListener: (fn: (...args: unknown[]) => void) => void;
    };
  };
  setTimeout: (fn: () => void, ms: number) => unknown;
  clearTimeout: (id: unknown) => void;
}

export function handleDebuggerDetach(
  source: { tabId?: number },
  reason: string,
  deps: ReattachDeps,
): void;

export function cancelAllPendingReattach(pendingReattach: Map<number, () => void>): void;
