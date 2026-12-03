
import React from 'react'
import Sidebar from '../Components/Sidebar/Sidebar'
import Navbar from '../Components/Navbar/Navbar'
import './AdminLayout.css'
import AdminRoute from '../../Routes/AdminRoute'

const AdminLayout = () => {
    return (
        <div className="admin-layout">

            {/* Sidebar */}
            <Sidebar />

            {/* Main Area */}
            <div className="admin-main">

                {/* Navbar */}
                <Navbar />

                {/* Page Content */}
                <main className="admin-content">
                    <AdminRoute />
                </main>

            </div>

        </div>
    )
}

export default AdminLayout
