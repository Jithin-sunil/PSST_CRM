
import React, { useState } from 'react';
import './Enquiries.css';

const Enquiries = () => {

    const [showForm, setShowForm] = useState(true);

    const enquiries = [
        {
            name: 'Sana Mohammed',
            category: 'Course',
            details: 'Interested in technical training',
            status: 'Open',
            educationType: 'College'
        },
        {
            name: 'Devika S',
            category: 'Project',
            details: 'Interested in technical training',
            status: 'Open',
            educationType: 'College'
        },
        {
            name: 'Rahul Kumar',
            category: 'Course',
            details: 'Interested in technical training',
            status: 'Open',
            educationType: 'School'
        },
        {
            name: 'Fathima N',
            category: 'Project',
            details: 'Interested in technical training',
            status: 'Open',
            educationType: 'College'
        },
        {
            name: 'Aswin K',
            category: 'Course',
            details: 'Interested in technical training',
            status: 'Open',
            educationType: 'Other'
        },
        {
            name: 'Sneha Raj',
            category: 'Project',
            details: 'Interested in technical training',
            status: 'Open',
            educationType: 'College'
        }
    ];

    // Cancel form
    const handleCancel = () => {
        setShowForm(false);
    };




    return (
        <div className="enquiriesContainer">

            {/* Page Header */}
            <div className="enquiriesPageHeader">
                <h2>Enquiries</h2>
                <p>Manage records and associated workflows.</p>
            </div>

            {/* Enquiry Form */}
            {showForm && (
                <div className="enquiriesFormSection">

                    <p className="enquiriesRequiredNote">
                        Fields marked * are required.
                    </p>

                    <form>

                        <div className="enquiriesFormGrid">

                            {/* Enquiry Date */}
                            <div className="enquiriesFormGroup">
                                <label>Enquiry Date</label>
                                <input type="date" name="enquiryDate" />
                            </div>

                            {/* Name */}
                            <div className="enquiriesFormGroup">
                                <label>Name *</label>
                                <input type="text" name="name" placeholder="Name"
                                    required />
                            </div>

                            {/* Mobile */}
                            <div className="enquiriesFormGroup">
                                <label>Mobile Number</label>
                                <input type="tel" name="mobile" placeholder="Mobile Number" />
                            </div>

                            {/* Address */}
                            <div className="enquiriesFormGroup fullWidth">
                                <label>Address</label>
                                <textarea name="address" placeholder="Enter address" />
                            </div>

                            {/* Category */}
                            <div className="enquiriesFormGroup">
                                <label>Category</label>
                                <select name="category">
                                    <option value="">Choose Category</option>
                                    <option value="Course">Course</option>
                                    <option value="Project">Project</option>
                                    <option value="Other">Other</option>
                                </select>
                            </div>

                            {/* Enquiry Details */}
                            <div className="enquiriesFormGroup fullWidth">
                                <label>Enquiry Details</label>
                                <textarea name="enquiryDetails" placeholder="Enter enquiry details" />
                            </div>

                            {/* Education Type */}
                            <div className="enquiriesFormGroup fullWidth">
                                <label>Education Type</label>

                                <div className="enquiriesRadioGroup">

                                    <label>
                                        <input type="radio" name="educationType" value="College" />
                                        College
                                    </label>

                                    <label>
                                        <input type="radio" name="educationType" value="School" />
                                        School
                                    </label>

                                    <label>
                                        <input type="radio" name="educationType" value="Other" />
                                        Other
                                    </label>

                                </div>
                            </div>

                            {/* College Name */}
                            <div className="enquiriesFormGroup">
                                <label>College Name</label>
                                <select name="collegeName">
                                    <option value="">Choose College Name</option>
                                    <option value="ABC College">ABC College</option>
                                    <option value="XYZ College">XYZ College</option>
                                </select>
                            </div>

                            {/* Programme */}
                            <div className="enquiriesFormGroup">
                                <label>Programme</label>
                                <select name="programme">
                                    <option value="">Choose Programme</option>
                                    <option value="MERN Stack">MERN Stack</option>
                                    <option value="Python">Python</option>
                                    <option value="Java">Java</option>
                                </select>
                            </div>

                            {/* Specialization */}
                            <div className="enquiriesFormGroup">
                                <label>Specialization</label>
                                <select name="specialization">
                                    <option value="">Choose Specialization</option>
                                    <option value="Web Development">Web Development</option>
                                    <option value="Full Stack Development">Full Stack Development</option>
                                </select>
                            </div>

                        </div>

                        {/* Form Buttons */}
                        <div className="enquiriesFormActions">

                            <button type="button" className="enquiriesOutlineBtn">
                                Reset
                            </button>

                            <button type="button" className="enquiriesOutlineBtn" onClick={handleCancel}>
                                Cancel
                            </button>

                            <button type="submit" className="enquiriesSaveBtn">
                                Save
                            </button>

                        </div>

                    </form>
                </div>
            )}

            {/* Enquiries List */}
            <div className="enquiriesListCard">

                <div className="enquiriesListHeader">

                    <div className="enquiriesListTitle">
                        <h3>Enquiries List</h3>

                        <input type="text" className="enquiriesSearchInput" placeholder="Search enquiries..."
                        />

                        <select className="enquiriesFilter">
                            <option>All Category</option>
                            <option>Course</option>
                            <option>Project</option>
                            <option>Other</option>
                        </select>

                        <select className="enquiriesFilter">
                            <option>All Status</option>
                            <option>Open</option>
                            <option>Closed</option>
                        </select>

                        <select className="enquiriesFilter">
                            <option>All Education Type</option>
                            <option>College</option>
                            <option>School</option>
                            <option>Other</option>
                        </select>
                    </div>

                    <button className="enquiriesAddBtn" onClick={() => setShowForm(true)}>
                        + Add New
                    </button>

                </div>

                {/* Enquiries Table */}
                <div className="enquiriesTableWrapper">

                    <table className="enquiriesTable">

                        <thead>
                            <tr>
                                <th>Sl No</th>
                                <th>Student Name</th>
                                <th>Category</th>
                                <th>Enquiry Details</th>
                                <th>Status</th>
                                <th>Actions</th>
                            </tr>
                        </thead>

                        <tbody>

                            {enquiries.map((enquiry, index) => (

                                <tr key={index}>

                                    <td>{index + 1}</td>
                                    <td>{enquiry.name}</td>
                                    <td>{enquiry.category}</td>
                                    <td>{enquiry.details}</td>

                                    <td>
                                        <span className="enquiriesStatus">
                                            {enquiry.status}
                                        </span>
                                    </td>

                                    <td>
                                        <div className="enquiriesActionButtons">

                                            <button className="enquiriesEditBtn">
                                                Edit
                                            </button>

                                            <button className="enquiriesDeleteBtn">
                                                Delete
                                            </button>

                                            <button className="enquiriesConvertBtn">
                                                Convert to Admission
                                            </button>

                                            <button className="enquiriesFollowBtn">
                                                Follow Up
                                            </button>

                                        </div>
                                    </td>

                                </tr>

                            ))}

                        </tbody>

                    </table>

                </div>

                {/* Pagination */}
                <div className="enquiriesPagination">

                    <span>Showing 1–6 of 7 records</span>

                    <div>
                        <button disabled>Previous</button>
                        <span>Page 1 / 2</span>
                        <button>Next</button>
                    </div>

                </div>

            </div>

        </div>
    );
};

export default Enquiries;
