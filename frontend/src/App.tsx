import React from 'react';
import Predictor from './components/Predictor';
import { Github, Mail, ShieldCheck } from 'lucide-react';

const App: React.FC = () => {
  return (
    <div className="min-h-screen flex flex-col">
      {/* Header */}
      <header className="py-6 px-4 md:px-8 flex items-center justify-between max-w-7xl mx-auto w-full">
        <div className="flex items-center gap-2 group cursor-pointer">
          <div className="bg-primary/20 p-2 rounded-lg group-hover:scale-110 transition-transform">
            <Mail className="w-6 h-6 text-primary" />
          </div>
          <span className="font-bold text-xl tracking-tight">Spam<span className="text-primary">Guard</span></span>
        </div>
        
        <nav className="hidden md:flex items-center gap-6 text-sm font-medium text-gray-400">
          <a href="#" className="hover:text-white transition-colors">How it works</a>
          <a href="#" className="hover:text-white transition-colors">API Docs</a>
          <a href="https://github.com/amhakimouse" target="_blank" rel="noopener noreferrer" className="flex items-center gap-2 px-4 py-2 bg-white/5 hover:bg-white/10 rounded-full text-white transition-all">
            <Github className="w-4 h-4" />
            GitHub
          </a>
        </nav>
      </header>

      {/* Hero Section */}
      <main className="flex-grow container mx-auto px-4 py-12 md:py-20 flex flex-col items-center">
        <div className="text-center max-w-3xl space-y-6 mb-16">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-primary/10 border border-primary/20 text-primary text-xs font-bold uppercase tracking-wider mb-2">
            <ShieldCheck className="w-3 h-3" />
            AI-Powered Detection
          </div>
          <h1 className="text-5xl md:text-7xl font-extrabold tracking-tight">
            Detect <span className="gradient-text">Spam</span> in <br /> Seconds.
          </h1>
          <p className="text-lg text-gray-400 max-w-xl mx-auto">
            A high-performance machine learning model refactored for production. 
            Instant, accurate, and secure classification for your messages.
          </p>
        </div>

        <Predictor />
      </main>

      {/* Footer */}
      <footer className="py-8 border-t border-white/5 mt-20">
        <div className="container mx-auto px-4 flex flex-col md:flex-row items-center justify-between gap-4 text-sm text-gray-500">
          <p>© 2026 SpamGuard AI. All rights reserved.</p>
          <div className="flex items-center gap-1">
            Created by <a href="https://github.com/amhakimouse" className="text-primary hover:underline font-medium flex items-center gap-1.5" target="_blank" rel="noopener noreferrer">
              Hakim <Github className="w-4 h-4 inline" />
            </a>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default App;
