
import React, { useState, useEffect } from 'react';
import './Specializations.css';
import axios from 'axios';

const Specializations = () => {
    const [showForm, setShowForm] = useState(false);
    const [specialization, setSpecialization] = useState('');
    const [programme, setProgramme] = useState('');
    const [editID, setEditID] = useState('')
    const [programmeDataList, setProgrammeDataList] = useState([]);
    const [specializationList, setSpecializationList] = useState([])
    const [searchInput, setSearchInput] = useState('');

    const searchedItems = specializationList.filter((data) => data.specialization_name.toLowerCase().trim().startsWith(searchInput.toLowerCase().trim()));

    const fetchProgrammeData = async () => {
        try {
            const response = await axios.get("http://127.0.0.1:8000/programme/");
            console.log(response.data);
            setProgrammeDataList(response.data.ProgramData);
        }
        catch (error) {
            console.log(error);
        }
    };


    const fetchSpecializationData = async () => {
        try {
            const response = await axios.get("http://127.0.0.1:8000/specialization/");
            console.log(response.data);
            setSpecializationList(response.data.SpecializationData);
        }
        catch (error) {
            console.log(error);
        }
    };


    const handleReset = () => {
        setProgramme('');
        setSpecialization('');
    };



    const handleSave = async () => {

        if (!programme || !specialization.trim()) {
            alert("Please fill all fields");
            return;
        }

        const formData = new FormData();

        formData.append('SelectProgram', programme);
        formData.append('SpecializationName', specialization);

        try {

            if (editID) {
                // Update specialization
                const response = await axios.post(`http://127.0.0.1:8000/specializationupdate/${editID}/`, formData);
                alert(response.data.msg);
                fetchSpecializationData()

            } else {

                // Insert specialization
                const response = await axios.post("http://127.0.0.1:8000/specialization/", formData);
                alert(response.data.msg);
                fetchSpecializationData()
            }

            // Clear fields
            setProgramme('');
            setSpecialization('');
            setEditID(null);
        
            // Refresh listing
            fetchProgrammeData();

        } catch (error) {

            console.log(error);
            console.log(error.response?.data);
        }
    }

    const handleEdit = (data) => {
        setProgramme(data.program_id);
        setSpecialization(data.specialization_name);
        setEditID(data.id);
        setShowForm(true);
    }

    const handleDelete = async (id) => {
        try {
            const response = await axios.delete(`http://127.0.0.1:8000/specializationdelete/${id}/`);
            alert(response.data.msg);
            fetchSpecializationData();
        } catch (error) {
            console.log(error);
        }
    };

    useEffect(() => {
        fetchProgrammeData();
        fetchSpecializationData();
    }, []);

    return (
        <div className="specPage">

            <div className="specHeader">
                <div>
                    <h2>Specializations</h2>
                    <p>Manage records and associated workflows.</p>
                </div>

                <button
                    type="button"
                    className="specAddBtn"
                    onClick={() => { handleReset(); setShowForm(true); }}>
                    + Add New
                </button>
            </div>

            {showForm && (
                <div className="specFormCard">
                    <p className="specRequiredNote">
                        Fields marked * are required.
                    </p>

                    <div className="specFormGrid">

                        <div className="specFormGroup">
                            <label>Programme *</label>

                            <select value={programme} onChange={(e) => setProgramme(e.target.value)}>
                                <option value="">Choose Programme</option>
                                {programmeDataList.map((data) => (
                                    <option key={data.id} value={data.id}>
                                        {data.program_name}
                                    </option>
                                ))}
                            </select>
                        </div>

                        <div className="specFormGroup">
                            <label>Specialization Name *</label>

                            <input type="text" placeholder="Specialization Name" value={specialization} onChange={(e) => setSpecialization(e.target.value)} />
                        </div>

                    </div>

                    <div className="specFormActions">

                        <button type="button" className="specOutlineBtn" onClick={handleReset}>
                            Reset
                        </button>

                        <button type="button" className="specOutlineBtn" onClick={() => { setShowForm(false); handleReset(); }}>
                            Cancel
                        </button>

                        <button type="button" className="specSaveBtn" onClick={handleSave} >
                            {editID ? 'Update' : 'Save'}
                        </button>

                    </div>
                </div>
            )}

            <div className="specListCard">

                <div className="specListHeader">
                    <h3>Specializations List</h3>

                    <input type="text" className="specSearchInput" placeholder="Search specializations..." value={searchInput} onChange={(e) => setSearchInput(e.target.value)}/>

                    <select className="specFilterSelect" defaultValue="">
                        <option value="">All Programme</option>

                        {programmeDataList.map((data) => (
                            <option key={data.id} value={data.id}>
                                {data.program_name}
                            </option>
                        ))}
                    </select>
                </div>

                <table className="specTable">
                    <thead>
                        <tr>
                            <th>Sl No</th>
                            <th>Programme</th>
                            <th>Specialization</th>
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        {searchedItems.map((data, index) => (
                            
                            <tr key={data.id}>
                                <td>{index + 1}</td>

                                <td>{data.program__program_name}</td>

                                <td>{data.specialization_name}</td>

                                <td>
                                    <div className="specActionButtons">
                                        <button type="button" className="specEditBtn" onClick={() => handleEdit(data)}>
                                            Edit
                                        </button>

                                        <button type="button" className="specDeleteBtn" onClick={() => handleDelete(data.id)}>
                                            Delete
                                        </button>
                                    </div>
                                </td>
                            </tr>
                        ))}

                    </tbody>
                </table>

            </div>
        </div>
    );
};

export default Specializations;
