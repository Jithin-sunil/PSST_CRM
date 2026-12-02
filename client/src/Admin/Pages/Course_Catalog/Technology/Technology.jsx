import React, { useEffect, useState } from 'react';
import './Technology.css';
import axios from 'axios';

const Technology = () => {
    const [showForm, setShowForm] = useState(false);
    const [technology, setTechnology] = useState('')
    const [technologyData, setTechnologyData] = useState([])
    const [editId, setEditId] = useState(null)
    const [searchInput, setSearchInput] = useState('');

    const searchedItems = technologyData.filter((data) => data.technology_name.toLowerCase().trim().startsWith(searchInput.toLowerCase().trim()));

    // Insert and Update Technology

    const handleSave = async () => {
        try {
            if (!technology) {
                alert("Please Enter a Technology")
                return;
            }
            let response;
            if (editId) {
                const formData = new FormData();
                formData.append('TechnologyName', technology.trim());
                response = await axios.post(`http://127.0.0.1:8000/technologyupdate/${editId}/`, formData);
                setEditId(null)
            } else {
                const formData = new FormData();
                formData.append('TechnologyName', technology.trim());
                response = await axios.post('http://127.0.0.1:8000/technology/', formData);
            }
            alert(response.data.msg);
            setTechnology('');
            fetchTechnologyData()
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error || 'Something went wrong')

        }
    }

    // fetch Technology Data
    const fetchTechnologyData = async () => {
        try {
            const response = await axios.get('http://127.0.0.1:8000/technology/');
            console.log(response.data.TechnologyData);
            setTechnologyData(response.data.TechnologyData);
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error || 'Something went wrong');
        }
    };

    // Delete Technology Data
    const handleDelete = async (id) => {
        try {
            const response = await axios.delete(`http://127.0.0.1:8000/technologydelete/${id}/`);
            alert(response.data.msg);
            fetchTechnologyData();
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error || 'Something went wrong');
        }
    };


    // Edit Technology Data
    const handleEdit = (tech) => {
        setEditId(tech.id);
        setTechnology(tech.technology_name);
        setShowForm(true);
    }

    // Fetch technology data on component mount
    useEffect(() => {
        fetchTechnologyData();
    }, []);

    return (
        <div className="techPage">
            {/* Header Section */}
            <div className="techHeader">
                <div>
                    <h2>Technology</h2>
                    <p>Manage records and associated workflows.</p>
                </div>

                <button className="techAddBtn" onClick={() => setShowForm(true)}>
                    + Add New
                </button>
            </div>

            {/* Form Section */}
            {showForm && (
                <div className="techFormCard">
                    <p className="techRequiredNote">Fields marked * are required.</p>

                    <label>Technology Name *</label>
                    <input type="text" placeholder="Technology Name" value={technology} onChange={(e) => setTechnology(e.target.value)} />

                    <div className="techFormActions">
                        <button className="techOutlineBtn" onClick={() => { setTechnology('') }}>
                            Reset
                        </button>
                        <button className="techOutlineBtn" onClick={() => setShowForm(false)}>
                            Cancel
                        </button>
                        <button className="techSaveBtn" onClick={handleSave}>
                            {editId ? 'Update' : 'Save'}
                        </button>
                    </div>
                </div>
            )}

            {/* Listing Card Section */}
            <div className="techListCard">
                <div className="techListHeader">
                    <h3>Technology List</h3>
                    <input type="text" className="techSearchInput" placeholder="Search technology..." onChange={(e) => setSearchInput(e.target.value)} />
                </div>

                <table className="techTable">
                    <thead>
                        <tr>
                            <th>Sl No</th>
                            <th>Technology</th>
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        {searchedItems.map((tech, index) => (
                            <tr key={index}>
                                <td>{index + 1}</td>
                                <td>{tech.technology_name}</td>
                                <td>
                                    <button className="techEditBtn" onClick={() => handleEdit(tech)}>
                                        Edit
                                    </button>
                                    <button className="techDeleteBtn" onClick={() => handleDelete(tech.id)}>
                                        Delete
                                    </button>
                                </td>
                            </tr>
                        ))}

                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default Technology;