
import React, { useEffect, useState } from 'react';
import './FinancialYear.css';
import axios from 'axios';

const FinancialYear = () => {
    const [showForm, setShowForm] = useState(false);
    const [fromDate, setFromDate] = useState('');
    const [toDate, setToDate] = useState('');
    const [financialyearData, setFinancialyearData] = useState([]);
    const [editId, setEditId] = useState(null);
    const [searchInput, setSearchInput] = useState('');

    const searchedItems = financialyearData.filter((data) => data.financialyear_name.trim().startsWith(searchInput.trim()));

    const resetForm = () => {
        setFromDate('');
        setToDate('');
    };


    // Insert and Update Financial Year
    const handleSave = async () => {
        try {
            const formData = new FormData();
            formData.append('fromDate', fromDate);
            formData.append('toDate', toDate);

            let response;

            if (editId) {
                response = await axios.post(`http://127.0.0.1:8000/financial-yearupdate/${editId}/`, formData);
                setEditId(null);
            } else {
                response = await axios.post('http://127.0.0.1:8000/financial-year/', formData);
            }

            alert(response.data.msg);
            resetForm();
            fetchData();

        } catch (error) {
            console.log(error);
        }
    };


    // Fetch Financial Year Data
    const fetchData = async () => {
        try {
            const response = await axios.get('http://127.0.0.1:8000/financial-year/');
            setFinancialyearData(response.data.financialyearData);

        } catch (error) {
            console.log(error);
        }
    };


    // Delete Financial Year
    const handleDelete = async (id) => {
        try {
            const response = await axios.delete(`http://127.0.0.1:8000/financial-yeardelete/${id}/`);
            alert(response.data.msg);
            fetchData();

        } catch (error) {
            console.log(error);
        }
    };


    // Edit Financial Year
    const handleEdit = (data) => {
        setEditId(data.id);
        setFromDate(data.financialyear_startdate);
        setToDate(data.financialyear_enddate);
        setShowForm(true);
    };


    useEffect(() => {
        fetchData();
    }, []);


    return (
        <div className="fyPage">

            {/* Header Section */}
            <div className="fyHeader">
                <div>
                    <h2>Financial Year</h2>
                    <p>Manage records and associated workflows.</p>
                </div>

                <button type="button" className="fyAddBtn" onClick={() => { setEditId(null); resetForm(); setShowForm(true); }}>
                    + Add New
                </button>
            </div>


            {/* Form Section */}
            {showForm && (
                <div className="fyFormCard">
                    <p className="fyRequiredNote">Fields marked * are required.</p>

                    <div className="fyFormGrid">
                        <div className="fyFormGroup">
                            <label>From Date *</label>
                            <input type="date" value={fromDate} onChange={(e) => setFromDate(e.target.value)} />
                        </div>

                        <div className="fyFormGroup">
                            <label>To Date *</label>
                            <input type="date" value={toDate} onChange={(e) => setToDate(e.target.value)} />
                        </div>
                    </div>

                    <div className="fyFormActions">
                        <button type="button" className="fyOutlineBtn" onClick={resetForm}>
                            Reset
                        </button>

                        <button type="button" className="fyOutlineBtn" onClick={() => { resetForm(); setShowForm(false); setEditId(null); }}>
                            Cancel
                        </button>

                        <button type="button" className="fySaveBtn" onClick={handleSave}>
                            {editId ? 'Update' : 'Save'}
                        </button>
                    </div>
                </div>
            )}


            {/* Listing Card Section */}
            <div className="fyListCard">
                <div className="fyListHeader">
                    <h3>Financial Year List</h3>
                    <input type="text" className="fySearchInput" placeholder="Search financial year..." value={searchInput} onChange={(e) => setSearchInput(e.target.value)} />
                </div>

                <div className="fyTableWrapper">
                    <table className="fyTable">
                        <thead>
                            <tr>
                                <th>Sl No</th>
                                <th>Financial Year</th>
                                <th>From Date</th>
                                <th>To Date</th>
                                <th>Actions</th>
                            </tr>
                        </thead>

                        <tbody>
                            {searchedItems.map((data, index) => (
                                <tr key={data.id}>
                                    <td>{index + 1}</td>
                                    <td>{data.financialyear_name}</td>
                                    <td>{data.financialyear_startdate}</td>
                                    <td>{data.financialyear_enddate}</td>

                                    <td>
                                        <button
                                            type="button"
                                            className="fyEditBtn"
                                            onClick={() => handleEdit(data)}
                                        >
                                            Edit
                                        </button>

                                        <button
                                            type="button"
                                            className="fyDeleteBtn"
                                            onClick={() => handleDelete(data.id)}
                                        >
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

export default FinancialYear;
