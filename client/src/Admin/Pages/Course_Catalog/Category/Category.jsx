import React, { useEffect, useState } from 'react';
import './category.css';
import axios from 'axios';

const Category = () => {
    const [showForm, setShowForm] = useState(false);
    const [category, setCategory] = useState('');
    const [categoryData, setCategoryData] = useState([]);
    const [editId, setEditId] = useState(null);
    const [searchInput, setSearchInput] = useState('');

    const searchedItems = categoryData.filter((data) => data.category_name.toLowerCase().trim().startsWith(searchInput.toLowerCase().trim()));


    const handleSave = async () => {
        try {
            if (!category) {
                alert('Please Enter a Category');
                return;
            }
            let response;
            if (editId) {
                const formData = new FormData();
                formData.append('CategoryName', category.trim());
                response = await axios.post(`http://127.0.0.1:8000/categoryupdate/${editId}/`, formData);
                setEditId(null)
            } else {
                const formData = new FormData();
                formData.append('CategoryName', category.trim());
                response = await axios.post('http://127.0.0.1:8000/category/', formData);
            }
            alert(response.data.msg);
            setCategory('');
            fetchCategoryData();

        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error || 'Something went wrong');
        }
    }


    // Fetch Category Data

    const fetchCategoryData = async () => {
        try {
            const response = await axios.get('http://127.0.0.1:8000/category/');
            setCategoryData(response.data.CategoryData);
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error || 'Something went wrong');
        }
    }

    // Delete Category Data
    const handleDelete = async (id) => {
        try {
            const response = await axios.delete(`http://127.0.0.1:8000/categorydelete/${id}/`);
            alert(response.data.msg);
            fetchCategoryData();
        } catch (error) {
            console.log(error);
            alert(error.response?.data?.error || 'Something went wrong');
        }
    }


    // Edit Category Data
    const handleEdit = (category) => {
        setCategory(category.category_name);
        setShowForm(true);
        setEditId(category.id);
    }

    useEffect(() => {
        fetchCategoryData();
    }, []);

    return (
        <div className="categoryPage">
            {/* Header Section */}
            <div className="categoryHeader">
                <div>
                    <h2>Category</h2>
                    <p>Manage records and associated workflows.</p>
                </div>

                <button className="categoryAddBtn" onClick={() => setShowForm(true)}>
                    + Add New
                </button>
            </div>

            {/* Form Section */}
            {showForm && (
                <div className="categoryFormCard">
                    <p className="categoryRequiredNote">Fields marked * are required.</p>

                    <label>Category Name *</label>
                    <input type="text" placeholder="Category Name" value={category} onChange={(e) => setCategory(e.target.value)} />

                    <div className="categoryFormActions">
                        <button className="categoryOutlineBtn" onClick={() => {
                            setCategory('');
                        }}>
                            Reset
                        </button>
                        <button className="categoryOutlineBtn" onClick={() => {
                            setShowForm(false);
                            setEditId(null);
                        }}>
                            Cancel
                        </button>
                        <button className="categorySaveBtn" onClick={handleSave}>
                            {editId ? 'Update' : 'Save'}
                        </button>
                    </div>
                </div>
            )}

            {/* Listing Card Section */}
            <div className="categoryListCard">
                <div className="categoryListHeader">
                    <h3>category List</h3>
                    <input type="text" className="categorySearchInput" placeholder="Search category..." onChange={(e) => setSearchInput(e.target.value)} />
                </div>

                <table className="categoryTable">
                    <thead>
                        <tr>
                            <th>Sl No</th>
                            <th>category</th>
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        {searchedItems.map((category, index) => (
                            <tr key={index}>
                                <td>{index + 1}</td>
                                <td>{category.category_name}</td>
                                <td>
                                    <button className="categoryEditBtn" onClick={() => handleEdit(category)}>
                                        Edit
                                    </button>
                                    <button className="categoryDeleteBtn" onClick={() => handleDelete(category.id)}>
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



export default Category;