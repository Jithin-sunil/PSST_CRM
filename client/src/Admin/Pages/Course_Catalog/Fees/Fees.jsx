import React, { useEffect, useState } from 'react';
import axios from 'axios';
import './Fees.css';

const Fees = () => {
    const [showForm, setShowForm] = useState(false);
    const [editId, setEditId] = useState(null);
    const [categoryData, setCategoryData] = useState([]);
    const [category, setCategory] = useState('');
    const [fees, setFees] = useState('');
    const [technology, setTechnology] = useState('');
    const [technologyData, setTechnologyData] = useState([]);
    const [programme, setProgramme] = useState('');
    const [programmeData, setProgrammeData] = useState([]);
    const [financialYear, setFinancialYear] = useState('');
    const [financialYearData, setFinancialYearData] = useState([]);
    const [feesData, setFeesData] = useState([]);



    const fetchCategoryData = async () => {
        // Implementation for fetching category data
        try {
            const response = await axios.get('http://127.0.0.1:8000/category/');
            console.log(response.data);
            setCategoryData(response.data.CategoryData);
        } 
        catch (error) {
            console.log(error);
        }
    };

    const fetchTechnologyData = async () => {
        // Implementation for fetching technology data
        try {
            const response = await axios.get('http://127.0.0.1:8000/technology/');
            console.log(response.data);
            setTechnologyData(response.data.TechnologyData);
        } 
        catch (error) {
            console.log(error);
        }
    };

    const fetchProgrammeData = async () => {
        // Implementation for fetching programme data
        try {
            const response = await axios.get('http://127.0.0.1:8000/programme/');
            console.log(response.data);
            setProgrammeData(response.data.ProgramData);
        } 
        catch (error) {
            console.log(error);
        }
    };

    const fetchFinancialYearData = async () => {
        // Implementation for fetching financial year data
        try {
            const response = await axios.get('http://127.0.0.1:8000/financial-year/');
            console.log(response.data);
            setFinancialYearData(response.data.financialyearData);
        } 
        catch (error) {
            console.log(error);
        }
    };

    const fetchFeesData = async () => {
    try {
        const response = await axios.get('http://127.0.0.1:8000/fees/');
        console.log("Fees Response:", response.data);
        setFeesData(response.data.feesData);
    }
    catch (error) {
        console.log( error);
    }
    };

    useEffect(() => {
        fetchCategoryData();
        fetchTechnologyData();
        fetchProgrammeData();
        fetchFinancialYearData();
        fetchFeesData();
    }, []);


    const handleSave = async () => {
        // Implementation for saving fees data
        if (!category || !programme || !technology || !financialYear || !fees) {
            alert("Please fill all required fields");
            return;
        }

        const formData = new FormData();
        formData.append('CategoryName', category);
        formData.append('ProgrammeName', programme);
        formData.append('TechnologyName', technology);
        formData.append('FinancialYear', financialYear);
        formData.append('feeAmount', fees);

        if (editId) {
            try {
                const response = await axios.post(`http://127.0.0.1:8000/fees/${editId}/`, formData);
                alert(response.data.msg);
            } catch (error) {
                console.log(error);
            }
        } else {
            try {
                const response = await axios.post('http://127.0.0.1:8000/fees/', formData);
                alert(response.data.msg);
            } catch (error) {
                console.log(error);
            }
        }
        fetchFeesData();
    };


    const handleReset = () => {
        setCategory('');
        setProgramme(''); 
        setTechnology('');
        setFinancialYear('');
        setFees('');
    };

    const handleEdit = (fee) => {
        setEditId(fee.id);
        setCategory(fee.category);
        setProgramme(fee.programme);
        setTechnology(fee.technology);
        setFinancialYear(fee.financialYear);
        setFees(fee.fees);
        setShowForm(true);
    };

    const handleDelete = async (id) => {
        try {
            const response = await axios.delete(`http://127.0.0.1:8000/fees/${id}/`);
            alert(response.data.msg);
        } catch (error) {
            console.log(error);
        }

        fetchFeesData();
    };

    const handleCancel = () => {
        setShowForm(false);
        setEditId(null);
        handleReset();
    }

    return (
        <div className="feesPage">
            {/* Header Section with Add Button on Same Level */}
            <div className="feesHeader">
                <div>
                    <h2>Fees</h2>
                    <p>Manage records and associated workflows.</p>
                </div>

                <button className="feesAddBtn" onClick={() => setShowForm(true)}>
                     + Add New
                </button>
            </div>

            {/* Form Section */}
            {showForm && (
                <div className="feesFormCard">
                    <p className="feesRequiredNote">Fields marked * are required.</p>

                    <div className="feesFormGrid">
                        <div className="feesFormGroup">
                            <label>Choose Category</label>
                            <select value={category} onChange={(e) => setCategory(e.target.value)}>
                                <option value="">Choose Category</option>
                                {categoryData.map((category) => (
                                    <option key={category.id} value={category.id}>
                                        {category.category_name}
                                    </option>
                                ))}
                            </select>
                        </div>

                        <div className="feesFormGroup">
                            <label>Programme</label>
                            <select value={programme} onChange={(e) => setProgramme(e.target.value)}>
                                <option value="">Choose Programme</option>
                                {programmeData.map((programme) => (
                                    <option key={programme.id} value={programme.id}>
                                        {programme.program_name}
                                    </option>
                                ))}
                            </select>
                        </div>

                        <div className="feesFormGroup">
                            <label>Technology</label>
                            <select value={technology} onChange={(e) => setTechnology(e.target.value)}>
                                <option value="">Choose Technology</option>
                                {technologyData.map((tech) => (
                                    <option key={tech.id} value={tech.id}>
                                        {tech.technology_name}
                                    </option>
                                ))}
                            </select>
                        </div>

                        <div className="feesFormGroup">
                            <label>Financial Year</label>
                            <select value={financialYear} onChange={(e) => setFinancialYear(e.target.value)}>
                                <option value="">Choose Financial Year</option>
                                {financialYearData.map((year) => (
                                    <option key={year.id} value={year.id}>
                                        {year.financialyear_name}
                                    </option>
                                ))}
                            </select>
                        </div>
                   
                        <div className="feesFormGroup">
                            <label>Fees</label>
                            <input type="text" value={fees} onChange={(e) => setFees(e.target.value)} placeholder="Fees" />
                        </div>
                    </div>

                    <div className="feesFormActions">
                        <button className="feesOutlineBtn" onClick={handleReset}>
                            Reset
                        </button>
                        <button className="feesOutlineBtn" onClick={handleCancel}>
                            Cancel
                        </button>
                        <button className="feesSaveBtn" onClick={handleSave}>
                            {editId ? 'Update' : 'Save'}
                        </button>
                    </div>
                </div>
            )}

            {/* Listing Card Section */}
            <div className="feesListCard">
                <div className="feesListHeader">
                    <h3>Fees List</h3>
                </div>

                <table className="feesTable">
                    <thead>
                        <tr>
                        <td>Sl No</td>
                        <td>Type</td>
                        <td>Programme / Course</td>
                        <td>Technology</td>
                        <td>Financial Year</td>
                        <td>Fees</td>
                        <td>Actions</td>
                        </tr>
                    </thead>

                    <tbody>
                    {feesData.map((fee, index) => (
                        <tr key={fee.id}>
                            <td>{index + 1}</td>
                            <td>{fee.type}</td>
                            <td>{fee.programme}</td>
                            <td>{fee.technology}</td>
                            <td>{fee.financialYear}</td>
                            <td>{fee.fees}</td>
                            <td>
                            <button className="feesEditBtn" onClick={() => handleEdit(fee)}>
                                Edit
                            </button>

                            <button className="feesDeleteBtn" onClick={() => handleDelete(fee.id)}>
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
}

export default Fees;