
import React, { useState } from 'react'
import './Sidebar.css'
import image from '../../../assets/psst_logo.png'
import { Link, useLocation } from 'react-router-dom'
import { LogOut } from 'lucide-react'

const Sidebar = () => {

    const location = useLocation()
    const [isOpen, setIsOpen] = useState(false)

    const menuSections = [
        {
            title: 'OVERVIEW',
            items: [
                { name: 'Dashboard', path: '/admin/dashboard' }
            ]
        },
        {
            title: 'ACADEMIC SETUP',
            items: [
                { name: 'Academic Year', path: '/admin/academicyear' },
                { name: 'Financial Year', path: '/admin/financialyear' },
                { name: 'Universities', path: '/admin/universities' },
                { name: 'Colleges', path: '/admin/colleges' },
                { name: 'Programmes', path: '/admin/programmes' },
                { name: 'Specializations', path: '/admin/specializations' }
            ]
        },
        {
            title: 'COURSE CATALOG',
            items: [
                { name: 'Category', path: '/admin/category' },
                { name: 'Our Technologies', path: '/admin/technology' },
                { name: 'Fees', path: '/admin/fees' }
            ]
        },
        {
            title: 'ACCESS & STAFF',
            items: [
                { name: 'Users', path: '/admin/users' },
                { name: 'Roles', path: '/admin/roles' },
                { name: 'Role Mapping', path: '/admin/rolemapping' },
            ]
        },
        {
            title: 'STUDENT LIFECYCLE',
            items: [
                { name: 'Enquiries', path: '/admin/enquiries' },
                { name: 'Admissions', path: '/admin/admissions' },
                { name: 'Batches', path: '/admin/batches' },
                { name: 'Daily Log', path: '/admin/dailylog' }
            ]
        }
    ]

    return (
        <>
            {/* Mobile Menu Button - Only when sidebar is closed */}
            {!isOpen && (
                <button
                    type="button"
                    className="mobile-menu-btn"
                    onClick={() => setIsOpen(true)}
                    aria-label="Open menu"
                    aria-expanded={isOpen}
                >
                    <span></span>
                    <span></span>
                    <span></span>
                </button>
            )}

            {/* Mobile Overlay */}
            {isOpen && (
                <div
                    className="sidebar-overlay"
                    onClick={() => setIsOpen(false)}
                />
            )}

            <aside className={`sidebar ${isOpen ? 'sidebar-open' : ''}`}>

                {/* Logo */}
                <div className="sidebar-logo">

                    <img src={image} alt="Logo" width={220} height={80} />

                    {/* Close Button */}
                    <button
                        className="sidebar-close-btn"
                        onClick={() => setIsOpen(false)}
                        aria-label="Close menu"
                    >
                        &times;
                    </button>

                </div>

                {/* Sidebar Menu */}
                <div className="sidebar-menu">

                    {menuSections.map((section, index) => (
                        <div className="menu-section" key={index}>

                            <div className="section-title">
                                <span>{section.title}</span>
                            </div>

                            {section.items.map((item) => (
                                <Link
                                    to={item.path}
                                    key={item.path}
                                    className={`menu-item ${location.pathname === item.path ? 'active' : ''
                                        }`}
                                    onClick={() => setIsOpen(false)}
                                >
                                    <span className="menu-icon"></span>
                                    <span>{item.name}</span>
                                </Link>
                            ))}

                        </div>
                    ))}

                </div>

                {/* Logout Section */}
                <div className="sidebar-logout">
                    <button
                        type="button"
                        className="logout-btn"
                        onClick={() => {
                            // Add your logout functionality here
                        }}
                    >
                        <LogOut size={18} />
                        <span>Logout</span>
                    </button>
                </div>

            </aside>
        </>
    )
}

export default Sidebar
