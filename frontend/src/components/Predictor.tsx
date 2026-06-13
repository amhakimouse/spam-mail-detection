import React, { useState } from 'react';
import { Send, Loader2, AlertCircle, ShieldCheck, ShieldAlert } from 'lucide-react';
import axios from 'axios';
import { motion, AnimatePresence } from 'framer-motion';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

interface Prediction {
  prediction: string;
  is_spam: bool;
  confidence: number;
}

const Predictor: React.FC = () => {
  const [message, setMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<Prediction | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handlePredict = async () => {
    if (!message.trim()) return;
    
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await axios.post(`${API_URL}/predict`, { message });
      setResult(response.data);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to connect to the prediction service.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="w-full max-w-2xl mx-auto space-y-8">
      <div className="glass rounded-2xl p-6 md:p-8 space-y-6">
        <div className="space-y-2">
          <label className="text-sm font-medium text-gray-400">Message Content</label>
          <textarea
            className="w-full h-40 bg-black/30 border border-white/10 rounded-xl p-4 text-gray-200 focus:outline-none focus:ring-2 focus:ring-primary/50 transition-all resize-none"
            placeholder="Paste your email or SMS content here..."
            value={message}
            onChange={(e) => setMessage(e.target.value)}
          />
        </div>

        <button
          onClick={handlePredict}
          disabled={loading || !message.trim()}
          className="w-full py-4 bg-primary hover:bg-secondary disabled:opacity-50 disabled:cursor-not-allowed text-white font-semibold rounded-xl transition-all flex items-center justify-center gap-2 group"
        >
          {loading ? (
            <Loader2 className="w-5 h-5 animate-spin" />
          ) : (
            <>
              Check Message
              <Send className="w-4 h-4 group-hover:translate-x-1 group-hover:-translate-y-1 transition-transform" />
            </>
          )}
        </button>
      </div>

      <AnimatePresence>
        {error && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            className="p-4 bg-red-500/10 border border-red-500/20 rounded-xl flex items-center gap-3 text-red-400"
          >
            <AlertCircle className="w-5 h-5" />
            <p className="text-sm">{error}</p>
          </motion.div>
        )}

        {result && (
          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            className={`glass rounded-2xl p-8 border-t-4 ${
              result.is_spam ? 'border-t-red-500/50' : 'border-t-green-500/50'
            } flex flex-col items-center text-center space-y-4`}
          >
            <div className={`p-4 rounded-full ${
              result.is_spam ? 'bg-red-500/10 text-red-500' : 'bg-green-500/10 text-green-500'
            }`}>
              {result.is_spam ? <ShieldAlert className="w-12 h-12" /> : <ShieldCheck className="w-12 h-12" />}
            </div>
            
            <div className="space-y-1">
              <h3 className="text-2xl font-bold">{result.prediction}</h3>
              <p className="text-gray-400">
                Confidence: <span className="text-white">{(result.confidence * 100).toFixed(2)}%</span>
              </p>
            </div>

            <div className="w-full bg-white/5 rounded-full h-2 overflow-hidden">
              <motion.div 
                initial={{ width: 0 }}
                animate={{ width: `${result.confidence * 100}%` }}
                className={`h-full ${result.is_spam ? 'bg-red-500' : 'bg-green-500'}`}
              />
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
};

export default Predictor;
