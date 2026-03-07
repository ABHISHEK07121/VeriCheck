import React, { useState, useEffect } from 'react';
import './App.css'; // Import your animations
import { Shield, Search, Briefcase, FileText, AlertTriangle, CheckCircle, TrendingUp, Users, Zap, Eye, Lock, Globe } from 'lucide-react';
import logo from './Logo.png';

export default function App() {
  const [scrolled, setScrolled] = useState(false);
  const [activeTab, setActiveTab] = useState('news');
  const [checkText, setCheckText] = useState('');
  const [isChecking, setIsChecking] = useState(false);
  const [result, setResult] = useState(null);
  const [validationError, setValidationError] = useState(null);

  useEffect(() => {
    const handleScroll = () => {
      setScrolled(window.scrollY > 50);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  // UPDATED: Validation now applies to ALL tabs
  useEffect(() => {
    // Simple regex to check for a basic URL structure
    const urlRegex = /^(https?:\/\/|www\.)[^\s/$.?#].[^\s]*$/i;
    
    // Validate ALL input. If there is text, it MUST be a URL.
    if (checkText && !urlRegex.test(checkText)) {
      setValidationError('Error: A valid URL is required to proceed (e.g., https://example.com)');
    } else {
      setValidationError(null); // Clear error if valid or empty
    }
  }, [checkText]); // No longer depends on activeTab


  const handleCheck = () => {
    setIsChecking(true);
    setTimeout(() => {
      setResult({
        status: Math.random() > 0.5 ? 'verified' : 'suspicious',
        confidence: Math.floor(Math.random() * 30) + 70,
        details: 'Analysis complete based on multiple verification sources'
      });
      setIsChecking(false);
    }, 2000);
  };

  // UPDATED: Placeholders changed to reflect URL-only input
  const getPlaceholder = () => {
    switch (activeTab) {
      case 'news':
        return 'Paste news article URL...';
      case 'jobs':
        return 'Paste job posting URL...';
      case 'url':
        return 'Paste a URL to scan for credibility...';
      default:
        return 'Paste content to verify...';
    }
  };
// I CAN UPDATE STATS LATER BASED ON REAL DATA
const stats = [
    { icon: <Shield className="w-8 h-8" />, value: '0', label: 'Items Verified' },
    { icon: <Users className="w-8 h-8" />, value: '1', label: 'Active User' },
    { icon: <TrendingUp className="w-8 h-8" />, value: 'N/A', label: 'Accuracy (Calibrating)' },
    { icon: <Zap className="w-8 h-8" />, value: '---', label: 'Avg Check Time' }
  ];

  const features = [
    {
      icon: <FileText className="w-12 h-12" />,
      title: 'News Verification',
      description: 'Advanced AI algorithms detect fake news articles, misleading headlines, and misinformation in real-time.',
      color: 'from-blue-500 to-cyan-500'
    },
    {
      icon: <Briefcase className="w-12 h-12" />,
      title: 'Job Posting Analysis',
      description: 'Identify fraudulent job postings, scam employment offers, and protect yourself from recruitment fraud.',
      color: 'from-purple-500 to-pink-500'
    },
    {
      icon: <Globe className="w-12 h-12" />,
      title: 'URL Scanning',
      description: 'Check website credibility, detect phishing attempts, and verify domain authenticity instantly.',
      color: 'from-orange-500 to-red-500'
    },
    {
      icon: <Eye className="w-12 h-12" />,
      title: 'Deep Analysis',
      description: 'Multi-layered verification process using NLP, fact-checking databases, and behavioral patterns.',
      color: 'from-green-500 to-emerald-500'
    }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-purple-950 to-slate-950 text-white overflow-hidden">
      {/* Animated Background Elements */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-20 left-10 w-72 h-72 bg-purple-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-pulse"></div>
        <div className="absolute top-40 right-10 w-72 h-72 bg-cyan-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-pulse delay-700"></div>
        <div className="absolute bottom-20 left-1/3 w-72 h-72 bg-pink-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-pulse delay-1000"></div>
      </div>

      {/* Navigation */}
      <nav className={`fixed top-0 w-full z-50 transition-all duration-500 ${scrolled ? 'bg-slate-900/95 backdrop-blur-lg shadow-2xl' : 'bg-transparent'}`}>
        <div className="max-w-7xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3 group cursor-pointer">
              <img 
                src={logo} 
                alt="VeriCheck Logo" 
                className="w-10 h-10 group-hover:rotate-12 transition-transform duration-300" 
              />
              <span className="text-2xl font-bold bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">
                VeriCheck
              </span>
            </div>
            <div className="hidden md:flex space-x-8">
              {['Features', 'How It Works', 'Stats', 'About'].map((item) => (
                <a key={item} href={`#${item.toLowerCase().replace(/ /g, '-')}`}
                    className="text-gray-300 hover:text-cyan-400 transition-all duration-300 hover:scale-110 font-medium">
                  {item}
                </a>
              ))}
            </div>
            <button className="bg-gradient-to-r from-cyan-500 to-purple-500 px-6 py-2 rounded-full font-semibold hover:scale-105 transition-transform duration-300 shadow-lg hover:shadow-cyan-500/50">
              Get Started
            </button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="relative min-h-screen flex items-center justify-center px-6 pt-20">
        <div className="max-w-6xl mx-auto text-center space-y-8 relative z-10">
          <div className="space-y-4 animate-fade-in">
            <div className="inline-block">
              <span className="px-4 py-2 bg-cyan-500/20 border border-cyan-500/50 rounded-full text-cyan-300 text-sm font-semibold backdrop-blur-sm">
                Powered by Advanced AI
              </span>
            </div>
            <h1 className="text-6xl md:text-8xl font-bold leading-tight">
              <span className="bg-gradient-to-r from-cyan-400 via-purple-400 to-pink-400 bg-clip-text text-transparent animate-gradient">
                Truth in
              </span>
              <br />
              <span className="text-white">Every Click</span>
            </h1>
            <p className="text-xl md:text-2xl text-gray-300 max-w-3xl mx-auto leading-relaxed">
              Detect fake news, fraudulent job postings, and misinformation instantly with our AI-powered verification platform
            </p>
          </div>

          {/* Interactive Check Box */}
          <div className="max-w-3xl mx-auto mt-12 space-y-6">
            <div className="flex gap-4 justify-center mb-6">
              <button
                onClick={() => setActiveTab('news')}
                className={`px-6 py-3 rounded-xl font-semibold transition-all duration-300 ${
                  activeTab === 'news'
                    ? 'bg-gradient-to-r from-blue-500 to-cyan-500 shadow-lg shadow-cyan-500/50'
                    : 'bg-slate-800/50 hover:bg-slate-700/50'
                }`}
              >
                <FileText className="w-5 h-5 inline mr-2" />
                News
              </button>
              <button
                onClick={() => setActiveTab('jobs')}
                className={`px-6 py-3 rounded-xl font-semibold transition-all duration-300 ${
                  activeTab === 'jobs'
                    ? 'bg-gradient-to-r from-purple-500 to-pink-500 shadow-lg shadow-purple-500/50'
                    : 'bg-slate-800/5Same 0 hover:bg-slate-700/50'
                }`}
              >
                <Briefcase className="w-5 h-5 inline mr-2" />
                Jobs
              </button>
              <button
                onClick={() => setActiveTab('url')}
                className={`px-6 py-3 rounded-xl font-semibold transition-all duration-300 ${
                  activeTab === 'url'
                    ? 'bg-gradient-to-r from-orange-500 to-red-500 shadow-lg shadow-orange-500/50'
                    : 'bg-slate-800/50 hover:bg-slate-700/50'
                }`}
              >
                <Globe className="w-5 h-5 inline mr-2" />
                URL
              </button>
            </div>

            <div className="bg-slate-900/50 backdrop-blur-xl rounded-2xl p-8 shadow-2xl border border-slate-700/50 hover:border-cyan-500/50 transition-all duration-500">
              <div className="flex gap-4">
                <input
                  type="text"
                  placeholder={getPlaceholder()} // UPDATED: Placeholders are URL-specific
                  value={checkText}
                  onChange={(e) => setCheckText(e.target.value)}
                  className={`flex-1 bg-slate-800/50 border rounded-xl px-6 py-4 text-white placeholder-gray-400 focus:outline-none focus:border-cyan-500 transition-all duration-300 ${
                    validationError ? 'border-red-500/80' : 'border-slate-600'
                  }`}
                />
                <button
                  onClick={handleCheck}
                  // This logic now works universally
                  disabled={isChecking || !checkText || !!validationError}
                  className="bg-gradient-to-r from-cyan-500 to-purple-500 px-8 py-4 rounded-xl font-semibold hover:scale-105 transition-all duration-300 shadow-lg disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
                >
                  {isChecking ? (
                    <>
                      <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                      Checking...
                    </>
                  ) : (
                    <>
                      <Search className="w-5 h-5" />
                      Verify
                    </>
                  )}
                </button>
              </div>

              {/* Validation Warning Message */}
              {validationError && (
                <div className="mt-4 p-3 bg-red-500/10 border border-red-500/50 rounded-lg text-red-400 text-sm flex items-center gap-2 animate-fade-in">
                  <AlertTriangle className="w-4 h-4 flex-shrink-0" />
                  <span>{validationError}</span>
                </div>
              )}

              {/* Original Result Box */}
              {result && (
                <div className={`mt-6 p-6 rounded-xl border-2 ${
                  result.status === 'verified' 
                    ? 'bg-green-500/10 border-green-500/50' 
                    : 'bg-red-500/10 border-red-500/50'
                } animate-fade-in`}>
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-3">
                      {result.status === 'verified' ? (
                        <CheckCircle className="w-8 h-8 text-green-400" />
                      ) : (
                        <AlertTriangle className="w-8 h-8 text-red-400" />
                      )}
                      <div>
                        <h3 className="text-xl font-bold">
                          {result.status === 'verified' ? 'Verified Content' : 'Suspicious Content'}
                        </h3>
                        <p className="text-sm text-gray-300">{result.details}</p>
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="text-3xl font-bold">{result.confidence}%</div>
                      <div className="text-sm text-gray-400">Confidence</div>
                    </div>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section id="stats" className="py-24 px-6 relative z-10">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            {stats.map((stat, index) => (
              <div
                key={index}
                className="bg-slate-900/50 backdrop-blur-xl rounded-2xl p-8 border border-slate-700/50 hover:border-cyan-500/50 transition-all duration-500 hover:scale-105 group"
                style={{ animationDelay: `${index * 100}ms` }}
              >
                <div className="text-cyan-400 mb-4 group-hover:scale-110 transition-transform duration-300">
                  {stat.icon}
                </div>
                <div className="text-4xl font-bold mb-2 bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">
                  {stat.value}
                </div>
                <div className="text-gray-400">{stat.label}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="py-24 px-6 relative z-10">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16 space-y-4">
            <h2 className="text-5xl md:text-6xl font-bold">
              <span className="bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">
                Powerful Features
              </span>
            </h2>
            <p className="text-xl text-gray-300 max-w-2xl mx-auto">
              Comprehensive verification tools to protect you from misinformation and fraud
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {features.map((feature, index) => (
              <div
                key={index}
                className="bg-slate-900/50 backdrop-blur-xl rounded-2xl p-8 border border-slate-700/50 hover:border-cyan-500/50 transition-all duration-500 hover:scale-105 group"
              >
                <div className={`w-20 h-20 rounded-2xl bg-gradient-to-br ${feature.color} p-4 mb-6 group-hover:scale-110 transition-transform duration-300 shadow-lg`}>
                  <div className="text-white">
                    {feature.icon}
                  </div>
                </div>
                <h3 className="text-2xl font-bold mb-4">{feature.title}</h3>
                <p className="text-gray-300 leading-relaxed">{feature.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How It Works Section */}
      <section id="how-it-works" className="py-24 px-6 relative z-10">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-16 space-y-4">
            <h2 className="text-5xl md:text-6xl font-bold">
              <span className="bg-gradient-to-r from-purple-400 to-pink-400 bg-clip-text text-transparent">
                How It Works
              </span>
            </h2>
            <p className="text-xl text-gray-300">
              Three simple steps to verify any content
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {[
              { step: '01', title: 'Submit Content', desc: 'Paste URL or text you want to verify', icon: <FileText className="w-8 h-8" /> },
              { step: '02', title: 'AI Analysis', desc: 'Our AI analyzes multiple data sources', icon: <Zap className="w-8 h-8" /> },
              { step: '03', 'title': 'Get Results', desc: 'Receive detailed verification report', icon: <CheckCircle className="w-8 h-8" /> }
            ].map((item, index) => (
              <div key={index} className="relative">
                <div className="bg-slate-900/50 backdrop-blur-xl rounded-2xl p-8 border border-slate-700/50 hover:border-purple-500/50 transition-all duration-500 hover:scale-105">
                  <div className="text-6xl font-bold text-purple-500/20 mb-4">{item.step}</div>
                  <div className="text-purple-400 mb-4">{item.icon}</div>
                  <h3 className="text-2xl font-bold mb-3">{item.title}</h3>
                  <p className="text-gray-300">{item.desc}</p>
                </div>
                {index < 2 && (
                  <div className="hidden md:block absolute top-1/2 -right-4 w-8 h-0.5 bg-gradient-to-r from-purple-500 to-transparent"></div>
                )}
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-24 px-6 relative z-10">
        <div className="max-w-4xl mx-auto">
          <div className="bg-gradient-to-r from-cyan-500 to-purple-500 rounded-3xl p-12 text-center shadow-2xl shadow-purple-500/50">
            <Lock className="w-16 h-16 mx-auto mb-6" />
            <h2 className="text-4xl md:text-5xl font-bold mb-6">
              Start Verifying Today
            </h2>
            <p className="text-xl mb-8 opacity-90">
              Join thousands of users protecting themselves from misinformation
            </p>
            <button className="bg-white text-purple-600 px-10 py-4 rounded-full font-bold text-lg hover:scale-105 transition-transform duration-300 shadow-xl">
              Get Started Free
            </button>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer id="about" className="py-12 px-6 border-t border-slate-800 relative z-10">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
            <div>
              <div className="flex items-center space-x-2 mb-4">
                 <img 
                src={logo} 
                alt="VeriCheck Logo" 
                className="w-10 h-10 group-hover:rotate-12 transition-transform duration-300" 
              />
                <span className="text-xl font-bold">VeriCheck</span>
              </div>
              <p className="text-gray-400">Protecting truth in the digital age</p>
            </div>
            {[
              { title: 'Product', links: ['Features', 'Pricing', 'API', 'Documentation'] },
              { title: 'Company', links: ['About', 'Blog', 'Careers', 'Contact'] },
              { title: 'Legal', links: ['Privacy', 'Terms', 'Security', 'Compliance'] }
            ].map((col, index) => (
              <div key={index}>
                <h4 className="font-bold mb-4">{col.title}</h4>
                <ul className="space-y-2">
                  {col.links.map((link) => (
                    <li key={link}>
                      <a href="#!" className="text-gray-400 hover:text-cyan-400 transition-colors">
                        {link}
                      </a>
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
          <div className="text-center text-gray-400 pt-8 border-t border-slate-800">
            © 2024 VeriCheck. All rights reserved. Built with React.js & Tailwind CSS
          </div>
        </div>
      </footer>
    </div>
  );
}