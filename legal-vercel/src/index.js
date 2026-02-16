import { useState, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Scale, Upload, FileText, Sparkles, Volume2, Mic,
  Download, Loader2, Check, AlertCircle, Languages
} from 'lucide-react';
import { useDropzone } from 'react-dropzone';
import toast, { Toaster } from 'react-hot-toast';
import axios from 'axios';

const API_URL = process.env.API_URL || 'http://localhost:8000';

export default function Home() {
  const [inputMethod, setInputMethod] = useState('upload');
  const [language, setLanguage] = useState('english');
  const [text, setText] = useState('');
  const [summary, setSummary] = useState('');
  const [loading, setLoading] = useState(false);
  const [audioUrl, setAudioUrl] = useState(null);

  const onDrop = useCallback(async (acceptedFiles) => {
    const file = acceptedFiles[0];
    if (!file) return;

    setLoading(true);
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await axios.post(`${API_URL}/api/extract`, formData);
      setText(response.data.text);
      toast.success('Document text extracted successfully!');
    } catch (error) {
      toast.error('Failed to extract text from document');
      console.error(error);
    } finally {
      setLoading(false);
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'text/plain': ['.txt']
    },
    maxFiles: 1
  });

  const generateSummary = async () => {
    if (!text || text.length < 50) {
      toast.error('Please provide at least 50 characters of text');
      return;
    }

    setLoading(true);
    setSummary('');
    setAudioUrl(null);

    try {
      const response = await axios.post(`${API_URL}/api/summarize`, {
        text,
        language
      });

      setSummary(response.data.summary);
      toast.success('Summary generated successfully!');
    } catch (error) {
      toast.error('Failed to generate summary. Is Ollama running?');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const generateAudio = async () => {
    if (!summary) return;

    try {
      const formData = new FormData();
      formData.append('text', summary);
      formData.append('language', language);

      const response = await axios.post(`${API_URL}/api/tts`, formData, {
        responseType: 'blob'
      });

      const url = URL.createObjectURL(response.data);
      setAudioUrl(url);
      toast.success('Audio generated!');
    } catch (error) {
      toast.error('Failed to generate audio');
      console.error(error);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 via-white to-accent-50">
      <Toaster position="top-right" />
      
      {/* Hero Header */}
      <header className="relative overflow-hidden bg-gradient-to-r from-primary-600 via-primary-700 to-accent-600 text-white">
        <div className="absolute inset-0 bg-[url('/grid.svg')] opacity-10"></div>
        <div className="relative max-w-7xl mx-auto px-4 py-12 sm:px-6 lg:px-8">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="text-center"
          >
            <div className="flex justify-center mb-4">
              <motion.div
                animate={{ rotate: [0, 10, -10, 0] }}
                transition={{ duration: 2, repeat: Infinity }}
              >
                <Scale className="w-16 h-16" />
              </motion.div>
            </div>
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold mb-4">
              Legal Document Summarizer AI
            </h1>
            <p className="text-xl sm:text-2xl text-primary-100 max-w-3xl mx-auto">
              Transform complex legal documents into clear, concise summaries in Tamil & English
            </p>
            <div className="flex justify-center gap-4 mt-6">
              <div className="flex items-center gap-2 bg-white/10 backdrop-blur-sm px-4 py-2 rounded-full">
                <Sparkles className="w-5 h-5" />
                <span>Powered by Llama3</span>
              </div>
              <div className="flex items-center gap-2 bg-white/10 backdrop-blur-sm px-4 py-2 rounded-full">
                <Languages className="w-5 h-5" />
                <span>Tamil & English</span>
              </div>
            </div>
          </motion.div>
        </div>
        <div className="absolute bottom-0 left-0 right-0">
          <svg viewBox="0 0 1440 120" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M0 120L60 110C120 100 240 80 360 70C480 60 600 60 720 65C840 70 960 80 1080 85C1200 90 1320 90 1380 90L1440 90V120H1380C1320 120 1200 120 1080 120C960 120 840 120 720 120C600 120 480 120 360 120C240 120 120 120 60 120H0V120Z" fill="white"/>
          </svg>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 py-12 sm:px-6 lg:px-8">
        <div className="grid lg:grid-cols-2 gap-8">
          
          {/* Input Section */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.2 }}
            className="space-y-6"
          >
            <div className="bg-white rounded-2xl shadow-xl p-8 border border-gray-100">
              <h2 className="text-2xl font-bold text-gray-900 mb-6 flex items-center gap-2">
                <Upload className="w-6 h-6 text-primary-600" />
                Input Document
              </h2>

              {/* Language Selector */}
              <div className="mb-6">
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Select Language
                </label>
                <div className="grid grid-cols-2 gap-3">
                  {['english', 'tamil'].map((lang) => (
                    <button
                      key={lang}
                      onClick={() => setLanguage(lang)}
                      className={`px-4 py-3 rounded-xl font-medium transition-all ${
                        language === lang
                          ? 'bg-primary-600 text-white shadow-lg scale-105'
                          : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                      }`}
                    >
                      {lang === 'english' ? '🇬🇧 English' : '🇮🇳 Tamil'}
                    </button>
                  ))}
                </div>
              </div>

              {/* Input Method Tabs */}
              <div className="mb-6">
                <div className="flex gap-2 bg-gray-100 p-1 rounded-xl">
                  {[
                    { id: 'upload', icon: Upload, label: 'Upload' },
                    { id: 'paste', icon: FileText, label: 'Paste' },
                    { id: 'voice', icon: Mic, label: 'Voice' }
                  ].map(({ id, icon: Icon, label }) => (
                    <button
                      key={id}
                      onClick={() => setInputMethod(id)}
                      className={`flex-1 flex items-center justify-center gap-2 px-4 py-2 rounded-lg font-medium transition-all ${
                        inputMethod === id
                          ? 'bg-white text-primary-600 shadow'
                          : 'text-gray-600 hover:text-gray-900'
                      }`}
                    >
                      <Icon className="w-4 h-4" />
                      {label}
                    </button>
                  ))}
                </div>
              </div>

              {/* Input Content */}
              <AnimatePresence mode="wait">
                {inputMethod === 'upload' && (
                  <motion.div
                    key="upload"
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    exit={{ opacity: 0, y: -10 }}
                    {...getRootProps()}
                    className={`border-2 border-dashed rounded-xl p-12 text-center cursor-pointer transition-all ${
                      isDragActive
                        ? 'border-primary-500 bg-primary-50'
                        : 'border-gray-300 hover:border-primary-400 hover:bg-gray-50'
                    }`}
                  >
                    <input {...getInputProps()} />
                    <Upload className="w-12 h-12 mx-auto mb-4 text-gray-400" />
                    <p className="text-lg font-medium text-gray-900 mb-2">
                      {isDragActive ? 'Drop file here' : 'Drag & drop or click to upload'}
                    </p>
                    <p className="text-sm text-gray-500">
                      PDF, DOCX, or TXT files supported
                    </p>
                  </motion.div>
                )}

                {inputMethod === 'paste' && (
                  <motion.div
                    key="paste"
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    exit={{ opacity: 0, y: -10 }}
                  >
                    <textarea
                      value={text}
                      onChange={(e) => setText(e.target.value)}
                      placeholder="Paste your legal document text here..."
                      className="w-full h-64 px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-primary-500 focus:ring-2 focus:ring-primary-200 transition-all resize-none"
                    />
                  </motion.div>
                )}

                {inputMethod === 'voice' && (
                  <motion.div
                    key="voice"
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    exit={{ opacity: 0, y: -10 }}
                    className="bg-gradient-to-br from-accent-50 to-primary-50 rounded-xl p-12 text-center"
                  >
                    <Mic className="w-16 h-16 mx-auto mb-4 text-accent-600 animate-pulse-slow" />
                    <p className="text-lg font-medium text-gray-900 mb-2">
                      Voice Input Coming Soon
                    </p>
                    <p className="text-sm text-gray-500">
                      Record legal documents using your microphone
                    </p>
                  </motion.div>
                )}
              </AnimatePresence>

              {/* Character Count */}
              {text && (
                <div className="mt-4 flex items-center justify-between text-sm">
                  <span className="text-gray-500">
                    {text.length} characters
                  </span>
                  {text.length >= 50 ? (
                    <span className="flex items-center gap-1 text-green-600">
                      <Check className="w-4 h-4" />
                      Ready to summarize
                    </span>
                  ) : (
                    <span className="flex items-center gap-1 text-amber-600">
                      <AlertCircle className="w-4 h-4" />
                      Minimum 50 characters
                    </span>
                  )}
                </div>
              )}

              {/* Generate Button */}
              <button
                onClick={generateSummary}
                disabled={loading || !text || text.length < 50}
                className="w-full mt-6 px-6 py-4 bg-gradient-to-r from-primary-600 to-accent-600 text-white rounded-xl font-semibold hover:from-primary-700 hover:to-accent-700 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-lg hover:shadow-xl flex items-center justify-center gap-2"
              >
                {loading ? (
                  <>
                    <Loader2 className="w-5 h-5 animate-spin" />
                    Generating Summary...
                  </>
                ) : (
                  <>
                    <Sparkles className="w-5 h-5" />
                    Generate Summary
                  </>
                )}
              </button>
            </div>
          </motion.div>

          {/* Output Section */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.4 }}
            className="space-y-6"
          >
            <div className="bg-white rounded-2xl shadow-xl p-8 border border-gray-100 min-h-[600px] flex flex-col">
              <h2 className="text-2xl font-bold text-gray-900 mb-6 flex items-center gap-2">
                <FileText className="w-6 h-6 text-primary-600" />
                Summary Output
              </h2>

              {summary ? (
                <div className="flex-1 space-y-6">
                  <div className="bg-gradient-to-br from-primary-50 to-accent-50 rounded-xl p-6 border-2 border-primary-100">
                    <div className="prose prose-lg max-w-none">
                      <p className="text-gray-800 whitespace-pre-wrap leading-relaxed">
                        {summary}
                      </p>
                    </div>
                  </div>

                  {/* Action Buttons */}
                  <div className="grid grid-cols-2 gap-3">
                    <button
                      onClick={generateAudio}
                      className="flex items-center justify-center gap-2 px-4 py-3 bg-accent-600 text-white rounded-xl hover:bg-accent-700 transition-all shadow hover:shadow-lg"
                    >
                      <Volume2 className="w-5 h-5" />
                      Generate Audio
                    </button>
                    <button
                      onClick={() => {
                        const blob = new Blob([summary], { type: 'text/plain' });
                        const url = URL.createObjectURL(blob);
                        const a = document.createElement('a');
                        a.href = url;
                        a.download = `summary_${language}.txt`;
                        a.click();
                      }}
                      className="flex items-center justify-center gap-2 px-4 py-3 bg-primary-600 text-white rounded-xl hover:bg-primary-700 transition-all shadow hover:shadow-lg"
                    >
                      <Download className="w-5 h-5" />
                      Download Text
                    </button>
                  </div>

                  {/* Audio Player */}
                  {audioUrl && (
                    <motion.div
                      initial={{ opacity: 0, scale: 0.95 }}
                      animate={{ opacity: 1, scale: 1 }}
                      className="bg-gradient-to-r from-accent-50 to-primary-50 rounded-xl p-6"
                    >
                      <h3 className="text-sm font-medium text-gray-700 mb-3 flex items-center gap-2">
                        <Volume2 className="w-4 h-4" />
                        Audio Summary
                      </h3>
                      <audio controls className="w-full" src={audioUrl}>
                        Your browser does not support audio playback.
                      </audio>
                    </motion.div>
                  )}
                </div>
              ) : (
                <div className="flex-1 flex items-center justify-center">
                  <div className="text-center">
                    <motion.div
                      animate={{ y: [0, -10, 0] }}
                      transition={{ duration: 2, repeat: Infinity }}
                    >
                      <Sparkles className="w-16 h-16 mx-auto mb-4 text-gray-300" />
                    </motion.div>
                    <p className="text-lg text-gray-500">
                      Your summary will appear here
                    </p>
                    <p className="text-sm text-gray-400 mt-2">
                      Upload a document and click "Generate Summary"
                    </p>
                  </div>
                </div>
              )}
            </div>
          </motion.div>
        </div>

        {/* Features Grid */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6 }}
          className="mt-16 grid md:grid-cols-3 gap-6"
        >
          {[
            {
              icon: Sparkles,
              title: 'AI-Powered',
              description: 'Uses Llama3 for intelligent summarization',
              color: 'primary'
            },
            {
              icon: Languages,
              title: 'Bilingual',
              description: 'Supports both Tamil and English languages',
              color: 'accent'
            },
            {
              icon: Volume2,
              title: 'Voice Output',
              description: 'Listen to summaries with text-to-speech',
              color: 'primary'
            }
          ].map((feature, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.7 + index * 0.1 }}
              className="bg-white rounded-xl p-6 shadow-lg hover:shadow-xl transition-all border border-gray-100"
            >
              <div className={`w-12 h-12 bg-gradient-to-br from-${feature.color}-100 to-${feature.color}-200 rounded-lg flex items-center justify-center mb-4`}>
                <feature.icon className={`w-6 h-6 text-${feature.color}-600`} />
              </div>
              <h3 className="text-lg font-semibold text-gray-900 mb-2">
                {feature.title}
              </h3>
              <p className="text-gray-600 text-sm">
                {feature.description}
              </p>
            </motion.div>
          ))}
        </motion.div>
      </main>

      {/* Footer */}
      <footer className="mt-16 bg-gray-50 border-t border-gray-200">
        <div className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
          <div className="text-center text-gray-600">
            <p className="mb-2">
              Legal Document Summarizer AI | Powered by Ollama Llama3
            </p>
            <p className="text-sm text-gray-500">
              ⚠️ For informational purposes only. Consult a legal professional for official advice.
            </p>
            <p className="text-xs text-gray-400 mt-2">
              Developed by Team Legal AI | III BCA DS B
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
}
