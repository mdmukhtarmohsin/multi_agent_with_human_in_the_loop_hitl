import React, { useState, useEffect } from 'react';
import { Button, Modal, ListGroup } from 'react-bootstrap';
import { getGlobalState, updateGlobalState } from './stateManagement'; // Assuming state management functions are defined in stateManagement.js

const MemoryComponent = () => {
    const [memoryEntries, setMemoryEntries] = useState([]);
    const [showModal, setShowModal] = useState(false);
    const [newEntry, setNewEntry] = useState('');

    useEffect(() => {
        // Load memory entries from global state on component mount
        const entries = getGlobalState('memoryEntries') || [];
        setMemoryEntries(entries);
    }, []);

    const handleAddEntry = () => {
        if (newEntry.trim()) {
            const updatedEntries = [...memoryEntries, newEntry];
            setMemoryEntries(updatedEntries);
            updateGlobalState('memoryEntries', updatedEntries);
            setNewEntry('');
            setShowModal(false);
        }
    };

    const handleDeleteEntry = (index) => {
        const updatedEntries = memoryEntries.filter((_, i) => i !== index);
        setMemoryEntries(updatedEntries);
        updateGlobalState('memoryEntries', updatedEntries);
    };

    return (
        <div className="memory-component">
            <h2>Memory Management</h2>
            <Button variant="primary" onClick={() => setShowModal(true)}>
                Add Memory Entry
            </Button>
            <ListGroup className="mt-3">
                {memoryEntries.map((entry, index) => (
                    <ListGroup.Item key={index} className="d-flex justify-content-between align-items-center">
                        {entry}
                        <Button variant="danger" onClick={() => handleDeleteEntry(index)}>Delete</Button>
                    </ListGroup.Item>
                ))}
            </ListGroup>

            <Modal show={showModal} onHide={() => setShowModal(false)}>
                <Modal.Header closeButton>
                    <Modal.Title>Add Memory Entry</Modal.Title>
                </Modal.Header>
                <Modal.Body>
                    <input
                        type="text"
                        value={newEntry}
                        onChange={(e) => setNewEntry(e.target.value)}
                        placeholder="Enter memory entry"
                        className="form-control"
                    />
                </Modal.Body>
                <Modal.Footer>
                    <Button variant="secondary" onClick={() => setShowModal(false)}>
                        Close
                    </Button>
                    <Button variant="primary" onClick={handleAddEntry}>
                        Save Changes
                    </Button>
                </Modal.Footer>
            </Modal>
        </div>
    );
};

export default MemoryComponent;