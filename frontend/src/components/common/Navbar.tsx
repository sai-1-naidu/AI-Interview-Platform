import React, { useState, useEffect } from 'react';
import { ThemeToggle } from './ThemeToggle';
import { motion} from 'framer-motion';

export const Navbar: React.FC = () => {
  const [isScrolled, setIsScrolled] = useState(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  useEffect(() => {
    const handleScroll = () => setIsScrolled(window.scrollY > 20);
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <nav className={`navbar navbar-expand-lg fixed-top transition-all ${isScrolled ? 'glass-panel py-2 mx-md-4 mt-3' : 'bg-transparent py-4'}`} style={{ zIndex: 1050 }}>
      <div className="container-fluid px-4">
        <a className="navbar-brand d-flex align-items-center fw-bold fs-4" href="#">
          <i className="bi bi-cpu-fill text-primary me-2 fs-3"></i>
          <span className="text-gradient">IntervAI</span>
        </a>

        <button 
          className="navbar-toggler border-0" 
          type="button" 
          onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
        >
          <i className={`bi ${mobileMenuOpen ? 'bi-x-lg' : 'bi-list'} fs-2`}></i>
        </button>

        <div className={`collapse navbar-collapse ${mobileMenuOpen ? 'show' : ''}`} id="navbarNav">
          <ul className="navbar-nav mx-auto mb-2 mb-lg-0 gap-2">
            {['Features', 'Platform', 'Metrics', 'Testimonials', 'FAQ'].map((item) => (
              <li className="nav-item" key={item}>
                <a className="nav-link fw-medium px-3 text-current" href={`#${item.toLowerCase()}`}>
                  {item}
                </a>
              </li>
            ))}
          </ul>
          
          <div className="d-flex align-items-center gap-3">
            <ThemeToggle />
            <button className="btn fw-semibold px-4 py-2 text-current bg-transparent border-0">Sign In</button>
            <motion.button 
              whileHover={{ scale: 1.02, boxShadow: '0 8px 20px rgba(37,99,235,0.25)' }}
              whileTap={{ scale: 0.98 }}
              className="btn text-white fw-semibold px-4 py-2"
              style={{ background: 'linear-gradient(135deg, #2563EB, #7C3AED)', borderRadius: '12px' }}
            >
              Start Free Trial
            </motion.button>
          </div>
        </div>
      </div>
    </nav>
  );
};