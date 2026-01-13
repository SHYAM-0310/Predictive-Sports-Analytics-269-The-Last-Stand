import React, { useEffect } from 'react';
import { useAppStore } from './store/useAppStore';
import Layout from './components/Layout/Layout';
import Dashboard from './components/Dashboard/Dashboard';
import { CricketAPI } from './services/api';
import './index.css';

function App() {
  const { darkMode, setError } = useAppStore();

  useEffect(() => {
    // Apply dark mode class to document
    if (darkMode) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  }, [darkMode]);

  useEffect(() => {
    // Health check on app load
    const checkAPIHealth = async () => {
      try {
        await CricketAPI.healthCheck();
        console.log('API is healthy');
      } catch (error) {
        console.warn('API health check failed:', error);
        setError('API connection failed. Using demo mode.');
      }
    };

    checkAPIHealth();
  }, [setError]);

  return (
    <div className="App min-h-screen bg-gray-50 dark:bg-gray-900 transition-colors duration-200">
      <Layout>
        <Dashboard />
      </Layout>
    </div>
  );
}

export default App;