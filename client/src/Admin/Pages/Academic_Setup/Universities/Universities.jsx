import React, { useEffect, useState } from 'react';
import './Universities.css';
import axios from 'axios';

const Universities = () => {
    const [showForm, setShowForm] = useState(false);
    const [university, setUniversity] = useState("")
    const [universityData, setUniversityData] = useState([])
    const [editId, setEditId] = useState(null)

    const [searchInput, setSearchInput] = useState('');

    const searchedItems = universityData.filter((data) => data.university_name.toLowerCase().trim().startsWith(searchInput.toLowerCase().trim()));

    const resetForm = () => {
        setUniversity('');
        setEditId(null);
    };


    // Insert and Update University
    const handleSave = async () => {
        try {
            if (!university) {
                alert('Please enter a university name');
                return;
            }
            let response;
            if (editId) {
                const formData = new FormData();
                formData.append('universityName', university.trim());
                response = await axios.post(`http://127.0.0.1:8000/universityupdate/${editId}/`, formData);
                setEditId(null)
            } else {
                const formData = new FormData();
                formData.append('universityName', university.trim());
                response = await axios.post('http://127.0.0.1:8000/university/', formData);

            }
            alert(response.data.msg)
            resetForm();
            fetchUniversityData()

        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error)

        }
    }

    // Fetch University Data
    const fetchUniversityData = async () => {
        try {
            const response = await axios.get('http://127.0.0.1:8000/university/')
            console.log(response.data.universityData);

            setUniversityData(response.data.universityData)

        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error)

        }
    }

    // Delete University
    const handleDelete = async (id) => {
        try {
            const response = await axios.delete(`http://127.0.0.1:8000/universitydelete/${id}/`)
            alert(response.data.msg)
            fetchUniversityData()
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error)
        }
    }


    // Edit University
    const handleEdit = (data) => {
        setEditId(data.id)
        setUniversity(data.university_name)
        setShowForm(true)
    }


    useEffect(() => {
        fetchUniversityData()
    }, [])

    return (
        <div className="uniPage">
            {/* Top Header Row: Title/Subtitle on left, + Add New on top right */}
            <div className="uniHeader">
                <div>
                    <h2>Universities</h2>
                    <p>Manage records and associated workflows.</p>
                </div>

                <button type="button" className="uniAddBtn" onClick={() => setShowForm(true)} >
                    + Add New
                </button>
            </div>

            {/* Form Section (Appears only after clicking + Add New) */}
            {showForm && (
                <div className="uniFormCard">
                    <p className="uniRequiredNote">Fields marked * are required.</p>

                    <label>University Name *</label>
                    <input type="text" placeholder="University Name" value={university} onChange={(e) => setUniversity(e.target.value)} />

                    <div className="uniFormActions">
                        <button type="button" className="uniOutlineBtn" onClick={resetForm}>
                            Reset
                        </button>
                        <button type="button" className="uniOutlineBtn" onClick={() => setShowForm(false)} >
                            Cancel
                        </button>
                        <button type="button" className="uniSaveBtn" onClick={handleSave}>
                            {editId ? 'Update' : 'Save'}
                        </button>
                    </div>
                </div>
            )}

            {/* Listing Card Section */}
            <div className="uniListCard">
                <div className="uniListHeader">
                    <h3>Universities List</h3>
                    <input type="text" className="uniSearchInput" placeholder="Search universities..." onChange={(e) => setSearchInput(e.target.value)} />
                </div>

               <div  className="uniTableWrapper">
                    <table className="uniTable">
                        <thead>
                            <tr>
                                <th>Sl No</th>
                                <th>University Name</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
    
                        <tbody>
                            {searchedItems.map((data, index) => (
                                <tr key={data.id}>
                                    <td>{index + 1}</td>
                                    <td>{data.university_name}</td>
                                    <td>
                                        <button type="button" className="uniEditBtn" onClick={() => handleEdit(data)}>
                                            Edit
                                        </button>
                                        <button type="button" className="uniDeleteBtn" onClick={() => handleDelete(data.id)}>
                                            Delete
                                        </button>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
               </div>
            </div>
        </div>
    );
};

export default Universities;