import React, { useEffect, useState } from 'react';
import './Colleges.css';
import axios from 'axios';
import Universities from '../Universities/Universities';

const Colleges = () => {
    const [showForm, setShowForm] = useState(false);
    const [universityData, setUniversityData] = useState([]);
    const [unversityId, setUniversityId] = useState(null);
    const [collegeName, setCollegeName] = useState('');
    const [location, setLocation] = useState('');
    const [autonomous, setAutonomous] = useState('');
    const [editId, setEditId] = useState(null);
    const [searchInput, setSearchInput] = useState('');
    const [collegeData, setCollegeData] = useState([]);

    const searchedItems = universityData.filter((data) => data.university_name.toLowerCase().trim().startsWith(searchInput.toLowerCase().trim()));

    const resetForm = () => {
        setUniversityId(null);
        setCollegeName('');
        setLocation('');
        setAutonomous('');
    }

    // Insert and Update College
    const handleSave = async () => {
        try {
            if (!unversityId || !collegeName) {
                alert('Please fill in all required fields');
                return;
            }
            let response;
            if (editId) {
                const formData = new FormData();
                formData.append('universityId', unversityId);
                formData.append('collegeName', collegeName.trim());
                formData.append('collegeAddress', location.trim());
                formData.append('collegeIsAutonomous', autonomous);
                response = await axios.post(`http://127.0.0.1:8000/collegeupdate/${editId}/`, formData);
                setEditId(null);
            } else {
                const formData = new FormData();
                formData.append('universityId', unversityId);
                formData.append('collegeName', collegeName.trim());
                formData.append('collegeAddress', location.trim());
                formData.append('collegeIsAutonomous', autonomous);
                response = await axios.post('http://127.0.0.1:8000/college/', formData);
            }
            alert(response.data.msg);
            resetForm();
            fetchCollegeData();
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error);
        }
    };


    // Fetch College Data
    const fetchCollegeData = async () => {
        try {
            const response = await axios.get('http://127.0.0.1:8000/college/')
            console.log(response.data.collegesData);
            setCollegeData(response.data.collegesData);
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error);
        }
    };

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


    // Delete College
    const handleDelete = async (id) => {
        try {
            const response = await axios.delete(`http://127.0.1:8000/collegedelete/${id}/`)
            alert(response.data.msg)
            fetchCollegeData()
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error)
        }
    }


    const handleEdit = (college) => {
        setEditId(college.id);
        setUniversityId(college.university_id);
        setCollegeName(college.college_name);
        setLocation(college.college_address);
        setAutonomous(college.college_isautonomous);
        setShowForm(true);
    }


    useEffect(() => {
        fetchUniversityData();
        fetchCollegeData();
    }, []);


    return (
        <div className="colPage">
            {/* Header Section with Add Button on Same Level */}
            <div className="colHeader">
                <div>
                    <h2>Colleges</h2>
                    <p>Manage records and associated workflows.</p>
                </div>

                <button type="button" className="colAddBtn" onClick={() => setShowForm(true)}>
                    + Add New
                </button>
            </div>

            {/* Form Section */}
            {showForm && (
                <div className="colFormCard">
                    <p className="colRequiredNote">Fields marked * are required.</p>

                    <div className="colFormGrid">
                        <div className="colFormGroup">
                            <label>University</label>
                            <select value={unversityId} onChange={(e) => setUniversityId(e.target.value)}>
                                <option selected={unversityId == null} disabled>Choose University</option>
                                {universityData.map((university) => (
                                    <option value={university.id} key={university.id}>{university.university_name}</option>
                                ))}
                            </select>
                        </div>

                        <div className="colFormGroup">
                            <label>College Name *</label>
                            <input type="text" placeholder="College Name" value={collegeName} onChange={(e) => setCollegeName(e.target.value)} />
                        </div>

                        <div className="colFormGroup">
                            <label>Location</label>
                            <input type="text" placeholder="Location" value={location} onChange={(e) => setLocation(e.target.value)} />
                        </div>

                        <div className="colFormGroup">
                            <label>Autonomous</label>
                            <select value={autonomous ?? ""} onChange={(e) => { const value = e.target.value; setAutonomous(value === "" ? null : value === "true"); }}>
                                <option value="" disabled>Choose Autonomous</option>
                                <option value="true">Yes</option>
                                <option value="false">No</option>
                            </select>
                        </div>
                    </div>

                    <div className="colFormActions">
                        <button type="button" className="colOutlineBtn" onClick={resetForm}>
                            Reset
                        </button>
                        <button type="button" className="colOutlineBtn" onClick={() => {
                            setShowForm(false)
                            resetForm()
                            setEditId(null)
                        }} >
                            Cancel
                        </button>
                        <button type="button" className="colSaveBtn" onClick={handleSave}>
                            {editId ? 'Update' : 'Save'}
                        </button>
                    </div>
                </div>
            )}

            {/* Listing Card Section */}
            <div className="colListCard">
                <div className="colListHeader">
                    <h3>Colleges List</h3>

                    <input type="text" className="colSearchInput" placeholder="Search colleges..."
                    />

                    <select className="colFilterSelect" defaultValue="">
                        <option value="" disabled>All University</option>
                        {universityData.map((university) => (
                            <option value={university.id} key={university.id}>{university.university_name}</option>
                        ))}
                    </select>
                </div>

                <div className="colTableWrapper">
                    <table className="colTable">
                        <thead>
                            <tr>
                                <th>Sl No</th>
                                <th>College Name</th>
                                <th>University</th>
                                <th>Location</th>
                                <th>Autonomous</th>
                                <th>Actions</th>
                            </tr>
                        </thead>

                        <tbody>
                            {collegeData.map((college, index) => (
                                <tr key={college.id}>
                                    <td>{index + 1}</td>
                                    <td>{college.college_name}</td>
                                    <td>{college.university__university_name}</td>
                                    <td>{college.college_address}</td>
                                    <td>{college.college_isautonomous ? 'Yes' : 'No'}</td>
                                    <td>
                                        <button type="button" className="colEditBtn" onClick={() => handleEdit(college)}>
                                            Edit
                                        </button>
                                        <button type="button" className="colDeleteBtn" onClick={() => handleDelete(college.id)}>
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

export default Colleges;