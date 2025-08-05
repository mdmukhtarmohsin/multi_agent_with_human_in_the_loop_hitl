const assert = require('assert');
const vscode = require('vscode');
const memoryTools = require('../src/memoryTools'); // Adjust the path as necessary

suite('Memory Tools Tests', function() {
    setup(function() {
        // Setup code to run before each test
        // This could include initializing the globalState and workspaceState
        this.globalState = new vscode.Memento('testGlobalState');
        this.workspaceState = new vscode.Memento('testWorkspaceState');
    });

    test('rememberFact stores a fact correctly', function() {
        const factKey = 'testFact';
        const factValue = 'This is a test fact.';
        
        memoryTools.rememberFact(this.workspaceState, factKey, factValue);
        
        const storedFact = this.workspaceState.get(factKey);
        assert.strictEqual(storedFact, factValue, 'The fact should be stored correctly.');
    });

    test('recallMemory retrieves a stored fact', function() {
        const factKey = 'testFact';
        const factValue = 'This is a test fact.';
        
        this.workspaceState.update(factKey, factValue);
        
        const recalledFact = memoryTools.recallMemory(this.workspaceState, factKey);
        assert.strictEqual(recalledFact, factValue, 'The recalled fact should match the stored fact.');
    });

    test('updateMemory modifies an existing fact', function() {
        const factKey = 'testFact';
        const initialValue = 'Initial value.';
        const updatedValue = 'Updated value.';
        
        this.workspaceState.update(factKey, initialValue);
        memoryTools.updateMemory(this.workspaceState, factKey, updatedValue);
        
        const storedValue = this.workspaceState.get(factKey);
        assert.strictEqual(storedValue, updatedValue, 'The fact should be updated correctly.');
    });

    test('recallMemory returns undefined for non-existent fact', function() {
        const factKey = 'nonExistentFact';
        
        const recalledFact = memoryTools.recallMemory(this.workspaceState, factKey);
        assert.strictEqual(recalledFact, undefined, 'Recalled fact should be undefined for non-existent key.');
    });

    teardown(function() {
        // Cleanup code to run after each test
        this.globalState = null;
        this.workspaceState = null;
    });
});