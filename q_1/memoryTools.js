import * as vscode from 'vscode';

// MemoryTools class to handle memory operations
class MemoryTools {
    constructor() {
        this.globalState = vscode.context.globalState;
        this.workspaceState = vscode.context.workspaceState;
    }

    // Store important information with context
    async rememberFact(key, value, isGlobal = false) {
        if (isGlobal) {
            await this.globalState.update(key, value);
        } else {
            await this.workspaceState.update(key, value);
        }
    }

    // Retrieve relevant memories based on queries
    async recallMemory(key, isGlobal = false) {
        if (isGlobal) {
            return this.globalState.get(key);
        } else {
            return this.workspaceState.get(key);
        }
    }

    // Modify and refine existing memory entries
    async updateMemory(key, newValue, isGlobal = false) {
        const existingValue = await this.recallMemory(key, isGlobal);
        if (existingValue) {
            await this.rememberFact(key, { ...existingValue, ...newValue }, isGlobal);
        }
    }

    // Prune memory entries based on relevance
    async pruneMemory(isGlobal = false) {
        const keys = isGlobal ? this.globalState.keys() : this.workspaceState.keys();
        for (const key of keys) {
            const value = await this.recallMemory(key, isGlobal);
            if (this.isMemoryIrrelevant(value)) {
                await this.forgetMemory(key, isGlobal);
            }
        }
    }

    // Remove a memory entry
    async forgetMemory(key, isGlobal = false) {
        if (isGlobal) {
            await this.globalState.update(key, undefined);
        } else {
            await this.workspaceState.update(key, undefined);
        }
    }

    // Check if a memory entry is irrelevant (custom logic can be implemented)
    isMemoryIrrelevant(value) {
        // Example logic: consider memory irrelevant if it has no data
        return !value || Object.keys(value).length === 0;
    }
}

// Export an instance of MemoryTools for use in other modules
export const memoryTools = new MemoryTools();