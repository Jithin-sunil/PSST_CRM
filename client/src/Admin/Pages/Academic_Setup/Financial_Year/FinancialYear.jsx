
import React, { useEffect, useState } from 'react';
import './FinancialYear.css';
import axios from 'axios';

const FinancialYear = () => {
    const [showForm, setShowForm] = useState(false);
    const [fromDate, setFromDate] = useState('');
    const [toDate, setToDate] = useState('');
    const [financialyearData, setFinancialyearData] = useState([]);
    const [editId, setEditId] = useState(null);

    const fetchData = async () => {
        try {
            const response = await axios.get('http://127.0.0.1:8000/financial-year/');
            setFinancialyearData(response.data.financialyearData);

        } catch (error) {
            console.log(error);
        }
    };

    const handleSave = async () => {
        console.log("Save button clicked");
        console.log("Edit ID:", editId);
        const formData = new FormData();

        formData.append('fromDate', fromDate);
        formData.append('toDate', toDate);

        if (editId) {
            try {
                // UPDATE existing financial year
                const response = await axios.post(
                    `http://127.0.0.1:8000/financial-yearupdate/${editId}/`,
                    formData
                );

                console.log(response.data);
                alert(response.data.msg)
                setEditId(null);
                fetchData()
                

            } catch (error) {
                console.log(error);
            }
        }
        else {
            try {
                const response = await axios.post('http://127.0.0.1:8000/financial-year/',formData);
                alert(response.data.msg);
                fetchData();

            } catch (error) {
                console.log(error);
            }
        }
    };

    useEffect(() => {
        fetchData();
    }, []);

    const handleEdit = async (data) => {
        try {
            setEditId(data.id);
            setFromDate(data.financialyear_startdate);
            setToDate(data.financialyear_enddate);
            setShowForm(true);

        } catch (error) {
            console.log(error);
        }
    };


    const handleDelete= async(id)=>{
        try {
            const response=await axios.delete(`http://127.0.0.1:8000/financial-yeardelete/${id}/`)
            alert(response.data.msg)
            fetchData()
        } 
        catch (error) {
            console.log(error);
            
        }
    }

    return (
        <div className="fyPage">

            {/* Header Section with Add Button on Same Level */}
            <div className="fyHeader">
                <div>
                    <h2>Financial Year</h2>
                    <p>Manage records and associated workflows.</p>
                </div>

                <button
                    className="fyAddBtn"
                    onClick={() => {
                        setEditId(null);
                        setFromDate('');
                        setToDate('');
                        setShowForm(true);
                    }}
                >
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
                            <input
                                type="date"
                                value={fromDate}
                                onChange={(e) => setFromDate(e.target.value)}
                            />
                        </div>

                        <div className="fyFormGroup">
                            <label>To Date *</label>
                            <input
                                type="date"
                                value={toDate}
                                onChange={(e) => setToDate(e.target.value)}
                            />
                        </div>
                    </div>

                    <div className="fyFormActions">
                        <button className="fyOutlineBtn">
                            Reset
                        </button>

                        <button
                            className="fyOutlineBtn"
                            onClick={() => {
                                setFromDate('');
                                setToDate('');
                                setShowForm(false);
                            }}
                        >
                            Cancel
                        </button>

                        <button className="fySaveBtn" onClick={handleSave}>
                            {editId ? 'Update' : 'Save'}
                        </button>
                    </div>
                </div>
            )}

            {/* Listing Card Section */}
            <div className="fyListCard">
                <div className="fyListHeader">
                    <h3>Financial Year List</h3>
                    <input
                        type="text"
                        className="fySearchInput"
                        placeholder="Search financial year..."
                    />
                </div>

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
                        {financialyearData.map((data, index) => (
                            <tr key={data.id}>
                                <td>{index + 1}</td>
                                <td>{data.financialyear_name}</td>
                                <td>{data.financialyear_startdate}</td>
                                <td>{data.financialyear_enddate}</td>

                                <td colSpan={2}>
                                    <button onClick={() => handleEdit(data)}>
                                        Edit
                                    </button>

                                    <button style={{ marginLeft: '10px' }} onClick={()=>handleDelete(data.id)}>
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

export default FinancialYear;
