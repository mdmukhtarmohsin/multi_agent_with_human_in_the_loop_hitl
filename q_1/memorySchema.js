import { workspace, ExtensionContext } from 'vscode';

// Memory schema for storing project facts, user preferences, and code patterns
class MemorySchema {
    constructor() {
        this.projectFacts = {};
        this.userPreferences = {};
        this.codePatterns = {};
    }

    // Store a fact related to the project
    rememberFact(key, value) {
        this.projectFacts[key] = value;
        this.saveToWorkspace();
    }

    // Retrieve a fact based on the key
    recallMemory(key) {
        return this.projectFacts[key] || null;
    }

    // Update an existing memory entry
    updateMemory(key, value) {
        if (this.projectFacts[key]) {
            this.projectFacts[key] = value;
            this.saveToWorkspace();
        }
    }

    // Store user preferences
    setUserPreference(key, value) {
        this.userPreferences[key] = value;
        this.saveToGlobalState();
    }

    // Get user preferences
    getUserPreference(key) {
        return this.userPreferences[key] || null;
    }

    // Store code patterns
    addCodePattern(key, pattern) {
        this.codePatterns[key] = pattern;
        this.saveToWorkspace();
    }

    // Retrieve code patterns
    getCodePattern(key) {
        return this.codePatterns[key] || null;
    }

    // Save project facts and user preferences to workspace and global state
    saveToWorkspace() {
        workspace.getConfiguration().update('memory.projectFacts', this.projectFacts, true);
    }

    saveToGlobalState() {
        const context = ExtensionContext.globalState;
        context.update('memory.userPreferences', this.userPreferences);
    }

    // Load memory from workspace and global state
    loadMemory() {
        this.projectFacts = workspace.getConfiguration().get('memory.projectFacts') || {};
        this.userPreferences = ExtensionContext.globalState.get('memory.userPreferences') || {};
    }
}

// Exporting the MemorySchema class for use in other parts of the extension
export default MemorySchema;