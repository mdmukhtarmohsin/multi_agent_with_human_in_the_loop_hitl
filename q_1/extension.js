const vscode = require('vscode');

class MemorySystem {
    constructor(context) {
        this.context = context;
        this.memorySchema = {
            projectFacts: {},
            userPreferences: {},
            codePatterns: {}
        };
    }

    // Store important information with context
    rememberFact(key, value, type) {
        if (this.memorySchema[type]) {
            this.memorySchema[type][key] = value;
            this.saveMemory();
        }
    }

    // Retrieve relevant memories based on queries
    recallMemory(key, type) {
        return this.memorySchema[type] ? this.memorySchema[type][key] : null;
    }

    // Modify and refine existing memory entries
    updateMemory(key, value, type) {
        if (this.memorySchema[type] && this.memorySchema[type][key]) {
            this.memorySchema[type][key] = value;
            this.saveMemory();
        }
    }

    // Save memory to VS Code's global state
    saveMemory() {
        this.context.globalState.update('memorySchema', this.memorySchema);
    }

    // Load memory from VS Code's global state
    loadMemory() {
        const savedMemory = this.context.globalState.get('memorySchema');
        if (savedMemory) {
            this.memorySchema = savedMemory;
        }
    }
}

function activate(context) {
    const memorySystem = new MemorySystem(context);
    memorySystem.loadMemory();

    // Example command to remember a fact
    let disposableRemember = vscode.commands.registerCommand('extension.rememberFact', async () => {
        const key = await vscode.window.showInputBox({ prompt: 'Enter the fact key' });
        const value = await vscode.window.showInputBox({ prompt: 'Enter the fact value' });
        memorySystem.rememberFact(key, value, 'projectFacts');
        vscode.window.showInformationMessage(`Fact remembered: ${key} - ${value}`);
    });

    // Example command to recall a memory
    let disposableRecall = vscode.commands.registerCommand('extension.recallMemory', async () => {
        const key = await vscode.window.showInputBox({ prompt: 'Enter the fact key to recall' });
        const value = memorySystem.recallMemory(key, 'projectFacts');
        if (value) {
            vscode.window.showInformationMessage(`Recalled fact: ${key} - ${value}`);
        } else {
            vscode.window.showWarningMessage(`No memory found for key: ${key}`);
        }
    });

    context.subscriptions.push(disposableRemember);
    context.subscriptions.push(disposableRecall);
}

function deactivate() {}

module.exports = {
    activate,
    deactivate
};