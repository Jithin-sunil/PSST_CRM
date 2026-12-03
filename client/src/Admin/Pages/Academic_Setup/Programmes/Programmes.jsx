import React, { useEffect, useState } from 'react';
import './Programmes.css';
import axios from 'axios';

const Programmes = () => {
    const [showForm, setShowForm] = useState(false);
    const[programme,setProgramme] = useState('')
    const[programmeDataList,setProgrammeDataList]=useState([])
    const [editID,setEditID]=useState('')
    const [searchInput, setSearchInput] = useState('');

    const searchedItems = programmeDataList.filter((data) => data.program_name.toLowerCase().trim().startsWith(searchInput.toLowerCase().trim()));


    const handleSave = async()=>{

            const formData = new FormData()
            formData.append("ProgrammeName",programme)
            
            if(editID){
                try {
                    const response=await axios.post(`http://127.0.0.1:8000/programmeupdate/${editID}/`,formData)
                    alert(response.data.msg);
                    setEditID(null)
                    fetchData()
                    
                } 
                catch (error) {
                    console.log(error);
                    
                }
            }

            else{

                try {

                const response=await axios.post("http://127.0.0.1:8000/programme/",formData)
                alert(response.data.msg)
                fetchData()
                    
                } 
                catch (error) 
                {
                    console.log(error);
                }
            }
    }

            


    const fetchData=async()=>{
        try {
            const response=await axios.get("http://127.0.0.1:8000/programme/")
            console.log(response.data);
            setProgrammeDataList(response.data.ProgramData)
        } 
        catch (error) {
            
            console.log(error);
        }
    }

    useEffect(()=>{
        fetchData()},[])


    const handleEdit=async(data)=>{
        try {
            console.log(data);
            
            setEditID(data.id)
            setProgramme(data.program_name)
            setShowForm(true)
        } 
        catch (error) {
            console.log(error);
            
        }
    }


    const handleReset=async()=>{

        setProgramme('')
    }

    const handleDelete=async(id)=>{
        try {
            console.log(id);
            const response=await axios.delete(`http://127.0.0.1:8000/programmedelete/${id}/`)
            
            alert(response.data.msg);
            fetchData()
            
        } catch (error) {
            console.log(error);
            
            
        }
    }

    return (
        <div className="progPage">
            {/* Header Section with Add Button on Same Level */}
            <div className="progHeader">
                <div>
                    <h2>Programmes</h2>
                    <p>Manage records and associated workflows.</p>
                </div>

                <button type="button" className="progAddBtn" onClick={() => setShowForm(true)}>
                    + Add New
                </button>
            </div>

            {/* Form Section */}
            {showForm && (
                <div className="progFormCard">
                    <p className="progRequiredNote">Fields marked * are required.</p>

                    <label>Programme Name *</label>
                    <input type="text" placeholder="Programme Name" value={programme} onChange={(e)=>setProgramme(e.target.value)}/>

                    <div className="progFormActions">
                        <button type="button" className="progOutlineBtn" onClick={handleReset}>
                            Reset
                        </button>
                        <button type="button" className="progOutlineBtn" onClick={() => setShowForm(false)}>
                            Cancel
                        </button>
                        <button type="button" className="progSaveBtn" onClick={handleSave}>
                            {editID ? 'Update' : 'Save'}
                        </button>
                    </div>
                </div>
            )}

            {/* Listing Card Section */}
            <div className="progListCard">
                <div className="progListHeader">
                    <h3>Programmes List</h3>
                    <input type="text" className="progSearchInput" placeholder="Search programmes..." value={searchInput} onChange={(e) => setSearchInput(e.target.value)}/>
                </div>

               <div className="progTableWrapper">
                    <table className="progTable">
                        <thead>
                            <tr>
                                <th>Sl No</th>
                                <th>Programme Name</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
    
                        <tbody>
                            {searchedItems.map((data,index)=>
                            <tr key={data.id}>
                                <td>{index+1}</td>
                                <td>{data.program_name}</td>
                                <td colSpan={2}>
                                <button className='progEditBtn' onClick={()=>handleEdit(data)}>Edit</button>
                                <button style={{marginLeft:'10px' }}className='progDeleteBtn' onClick={()=>handleDelete(data.id)}>Delete</button></td>
                            </tr>
                            )}     
                        </tbody>
                    </table>
               </div>
            </div>
        </div>
    );
};

export default Programmes;