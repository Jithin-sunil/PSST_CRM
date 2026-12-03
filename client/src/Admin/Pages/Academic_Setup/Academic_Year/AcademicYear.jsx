import React, { useEffect, useState } from 'react';
import axios from 'axios';
import './AcademicYear.css';

const AcademicYear = () => {
    const [showForm, setShowForm] = useState(false);
    const [fromDate, setFromDate] = useState('');
    const [toDate, setToDate] = useState('');
    const [academicYearData, setAcademicYearData] = useState([])
    const [editId, setEditId] = useState(null)
    const [searchInput, setSearchInput] = useState('');

    const searchedItems = academicYearData.filter((data) => data.academicyear_name.trim().startsWith(searchInput.trim()));

    const resetForm = () => {
        setFromDate('');
        setToDate('');
    };

    // Insert and Update Academic Year
    const handleSave = async () => {
        try {
            if (!fromDate || !toDate) {
                alert('Please fill in all required fields');
                return;
            }

            let response;
            if (editId) {
                const formData = new FormData();
                formData.append('fromDate', fromDate);
                formData.append('toDate', toDate);
                response = await axios.post(`http://127.0.0.1:8000/academic-yearupdate/${editId}/`, formData);
                setEditId(null)
            } else {
                const formData = new FormData();
                formData.append('fromDate', fromDate);
                formData.append('toDate', toDate);
                response = await axios.post('http://127.0.0.1:8000/academic-year/', formData);
            }
            alert(response.data.msg)
            resetForm();
            fetchAcademicYearData()
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error || 'Something went wrong');
        }
    };


    // Fetch Academic Year Data
    const fetchAcademicYearData = async () => {
        try {
            const response = await axios.get('http://127.0.0.1:8000/academic-year/')
            console.log(response.data.academicyearData);

            setAcademicYearData(response.data.academicyearData)
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error)

        }
    }

    // Delete Academic Year
    const handleDelete = async (id) => {
        try {
            const response = await axios.delete(`http://127.0.0.1:8000/academic-yeardelete/${id}/`)
            alert(response.data.msg)
            fetchAcademicYearData()
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error)
        }
    }

    // Edit Academic Year

    const handleEdit = (data) => {
        setEditId(data.id)
        setFromDate(data.academicyear_startdate)
        setToDate(data.academicyear_enddate)
        setShowForm(true)
    }


    // Initial Load
    useEffect(() => {
        fetchAcademicYearData()
    }, [])

    return (
        <div className="ayPage">
            {/* Header Section with Add Button on Same Level */}
            <div className="ayHeader">
                <div>
                    <h2>Academic Year</h2>
                    <p>Manage records and associated workflows.</p>
                </div>

                <button className="ayAddBtn" onClick={() => setShowForm(true)}>
                    + Add New
                </button>
            </div>

            {/* Form Section */}
            {showForm && (
                <div className="ayFormCard">
                    <p className="ayRequiredNote">Fields marked * are required.</p>

                    <div className="ayFormGrid">
                        <div className="ayFormGroup">
                            <label>From Date *</label>
                            <input type="date" value={fromDate} onChange={(e) => setFromDate(e.target.value)} />
                        </div>

                        <div className="ayFormGroup">
                            <label>To Date *</label>
                            <input type="date" value={toDate} onChange={(e) => setToDate(e.target.value)} />
                        </div>
                    </div>

                    <div className="ayFormActions">
                        <button className="ayOutlineBtn" onClick={resetForm}>Reset</button>
                        <button className="ayOutlineBtn" onClick={() => setShowForm(false)}>
                            Cancel
                        </button>
                        <button className="aySaveBtn" onClick={handleSave}>{editId ? 'Update' : 'Save'}</button>
                    </div>
                </div>
            )}

            {/* Listing Card Section */}
            <div className="ayListCard">
                <div className="ayListHeader">
                    <h3>Academic Year List</h3>
                    <input type="text" className="aySearchInput" placeholder="Search academic year..." onChange={(e) => setSearchInput(e.target.value)} />
                </div>

                <div className="ayTableWrapper">
                    <table className="ayTable">
                        <thead>
                            <tr>
                                <th>Sl No</th>
                                <th>Academic Year</th>
                                <th>From Date</th>
                                <th>To Date</th>
                                <th>Actions</th>
                            </tr>
                        </thead>

                        <tbody>
                            {searchedItems.map((data, index) => (
                                <tr key={data.id}>
                                    <td>{index + 1}</td>
                                    <td>{data.academicyear_name}</td>
                                    <td>{data.academicyear_startdate}</td>
                                    <td>{data.academicyear_enddate}</td>
                                    <td>
                                        <button className="ayEditBtn" onClick={() => handleEdit(data)}>Edit</button>
                                        <button className="ayDeleteBtn" onClick={() => handleDelete(data.id)}>Delete</button>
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

export default AcademicYear;