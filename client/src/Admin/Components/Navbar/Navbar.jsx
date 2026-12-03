
import React from 'react'
import './Navbar.css'
import { Bell, UserRound } from 'lucide-react'

const Navbar = () => {
    return (
        <nav className="navbar">

            {/* Right Section */}
            <div className="navbar-right">

                {/* Notification */}
                <div className="navbar-notification">
                    <Bell size={21} strokeWidth={1.8} />
                    <span className="notification-dot"></span>
                </div>

                {/* Profile */}
                <div className="navbar-profile">
                    <UserRound size={21} strokeWidth={1.8} />
                </div>

            </div>

        </nav>
    )
}

export default Navbar
