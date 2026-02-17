export function handleDebuggerDetach(source: { tabId?: number }, reason: string, deps: any): void;
export function cancelAllPendingReattach(pendingReattach: Map<number, () => void>): void;
