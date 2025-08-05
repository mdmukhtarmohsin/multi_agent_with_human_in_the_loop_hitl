const vscode = require('vscode');
const assert = require('assert');
const { MemoryManager } = require('../src/memoryManager'); // Adjust the path as necessary

suite('MemoryManager Tests', () => {
    let memoryManager;

    setup(() => {
        memoryManager = new MemoryManager();
    });

    test('should remember facts correctly', async () => {
        const factKey = 'projectName';
        const factValue = 'My Awesome Project';

        await memoryManager.rememberFact(factKey, factValue);
        const recalledValue = await memoryManager.recallMemory(factKey);

        assert.strictEqual(recalledValue, factValue, 'The recalled value should match the stored value');
    });

    test('should update existing memory', async () => {
        const factKey = 'projectName';
        const initialValue = 'My Awesome Project';
        const updatedValue = 'My Even More Awesome Project';

        await memoryManager.rememberFact(factKey, initialValue);
        await memoryManager.updateMemory(factKey, updatedValue);
        const recalledValue = await memoryManager.recallMemory(factKey);

        assert.strictEqual(recalledValue, updatedValue, 'The recalled value should match the updated value');
    });

    test('should recall multiple facts', async () => {
        const facts = {
            'projectName': 'My Awesome Project',
            'userPreference': 'darkMode',
            'codePattern': 'async/await'
        };

        for (const [key, value] of Object.entries(facts)) {
            await memoryManager.rememberFact(key, value);
        }

        for (const [key, value] of Object.entries(facts)) {
            const recalledValue = await memoryManager.recallMemory(key);
            assert.strictEqual(recalledValue, value, `The recalled value for ${key} should match the stored value`);
        }
    });

    test('should prune irrelevant memories', async () => {
        const irrelevantKey = 'temporaryData';
        const relevantKey = 'projectName';
        const relevantValue = 'My Awesome Project';

        await memoryManager.rememberFact(relevantKey, relevantValue);
        await memoryManager.rememberFact(irrelevantKey, 'Some temporary data');

        await memoryManager.pruneMemory();

        const recalledRelevantValue = await memoryManager.recallMemory(relevantKey);
        const recalledIrrelevantValue = await memoryManager.recallMemory(irrelevantKey);

        assert.strictEqual(recalledRelevantValue, relevantValue, 'Relevant memory should still be available');
        assert.strictEqual(recalledIrrelevantValue, undefined, 'Irrelevant memory should be pruned');
    });

    test('should handle non-existent memory recall gracefully', async () => {
        const nonExistentKey = 'nonExistentFact';
        const recalledValue = await memoryManager.recallMemory(nonExistentKey);

        assert.strictEqual(recalledValue, undefined, 'Recalling a non-existent memory should return undefined');
    });
});