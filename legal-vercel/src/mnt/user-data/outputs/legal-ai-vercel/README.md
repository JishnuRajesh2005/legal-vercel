# 🌐 Legal Document Summarizer AI - Vercel Web App

A modern, colorful web application with Next.js frontend and FastAPI backend, deployable on Vercel.

## ✨ Features

### 🎨 Beautiful UI
- **Gradient Backgrounds**: Eye-catching color schemes
- **Smooth Animations**: Framer Motion powered transitions
- **Responsive Design**: Works on all devices
- **Modern Components**: Tailwind CSS styling
- **Interactive Elements**: Drag-and-drop, hover effects

### ⚡ Technical Stack
- **Frontend**: Next.js 14 + React 18
- **Backend**: FastAPI + Python
- **Styling**: Tailwind CSS
- **Animations**: Framer Motion
- **Icons**: Lucide React
- **Notifications**: React Hot Toast

## 🏗️ Project Structure

```
legal-ai-vercel/
│
├── api/
│   ├── main.py              # FastAPI backend
│   └── requirements.txt     # Python dependencies
│
├── components/              # React components (optional)
├── pages/
│   ├── _app.js             # Next.js app wrapper
│   └── index.js            # Main page
│
├── styles/
│   └── globals.css         # Global styles
│
├── public/                 # Static assets
├── package.json            # Node dependencies
├── next.config.js          # Next.js config
├── tailwind.config.js      # Tailwind config
├── postcss.config.js       # PostCSS config
└── vercel.json            # Vercel deployment config
```

## 🚀 Local Development

### Prerequisites
- Node.js 18+
- Python 3.8+
- Ollama with Llama3 model

### Setup Steps

#### 1. Install Frontend Dependencies
```bash
npm install
```

#### 2. Install Backend Dependencies
```bash
cd api
pip install -r requirements.txt
cd ..
```

#### 3. Start Ollama
```bash
ollama serve
ollama pull llama3
```

#### 4. Start Backend (Terminal 1)
```bash
cd api
uvicorn main:app --reload --port 8000
```

#### 5. Start Frontend (Terminal 2)
```bash
npm run dev
```

#### 6. Open Browser
Navigate to `http://localhost:3000`

## 🎨 Design System

### Color Palette

```css
/* Primary Colors (Blue) */
primary-50: #eff6ff
primary-600: #3b82f6  /* Main brand color */
primary-700: #1d4ed8

/* Accent Colors (Purple) */
accent-50: #fdf4ff
accent-600: #d946ef  /* Secondary brand color */
accent-700: #a21caf

/* Neutral Colors */
gray-50: #f9fafb
gray-900: #111827
```

### Typography
- **Font Family**: Inter (Google Fonts)
- **Headings**: 700-900 weight
- **Body**: 400-600 weight

### Spacing Scale
- Base: 4px (0.25rem)
- Common: 4, 8, 12, 16, 24, 32, 48, 64px

### Border Radius
- Small: 8px (rounded-lg)
- Medium: 12px (rounded-xl)
- Large: 16px (rounded-2xl)

## 🌟 UI Components

### Gradient Backgrounds
```jsx
className="bg-gradient-to-r from-primary-600 to-accent-600"
```

### Animated Cards
```jsx
<motion.div
  initial={{ opacity: 0, y: 20 }}
  animate={{ opacity: 1, y: 0 }}
  transition={{ delay: 0.2 }}
>
  {/* Content */}
</motion.div>
```

### Hover Effects
```jsx
className="hover:shadow-xl transition-all duration-300"
```

### Glass Morphism
```jsx
className="bg-white/10 backdrop-blur-sm"
```

## 🔧 API Endpoints

### GET /
Health check
```bash
curl http://localhost:8000/
```

### GET /api/health
Check Ollama connection
```bash
curl http://localhost:8000/api/health
```

### POST /api/extract
Extract text from document
```bash
curl -X POST http://localhost:8000/api/extract \
  -F "file=@document.pdf"
```

### POST /api/summarize
Generate summary
```bash
curl -X POST http://localhost:8000/api/summarize \
  -H "Content-Type: application/json" \
  -d '{"text": "Legal document text", "language": "english"}'
```

### POST /api/tts
Generate audio
```bash
curl -X POST http://localhost:8000/api/tts \
  -F "text=Summary text" \
  -F "language=english"
```

## 🌐 Vercel Deployment

### Step 1: Prepare Vercel Account
1. Sign up at [vercel.com](https://vercel.com)
2. Install Vercel CLI:
   ```bash
   npm i -g vercel
   ```

### Step 2: Configure Environment Variables

In Vercel dashboard, add:
```
OLLAMA_URL=https://your-ollama-instance.com
OLLAMA_MODEL=llama3
```

**Important**: You need a publicly accessible Ollama instance for Vercel deployment.

### Step 3: Deploy

```bash
# Login to Vercel
vercel login

# Deploy
vercel

# Or for production
vercel --prod
```

### Alternative: Deploy via GitHub

1. Push code to GitHub
2. Import repository in Vercel
3. Configure environment variables
4. Deploy automatically

## ⚙️ Configuration

### Change API URL

Edit `next.config.js`:
```javascript
env: {
  API_URL: process.env.API_URL || 'http://localhost:8000',
}
```

### Customize Theme

Edit `tailwind.config.js`:
```javascript
theme: {
  extend: {
    colors: {
      primary: {
        600: '#YOUR_COLOR',
      },
    },
  },
}
```

### Modify Animations

Edit page component:
```javascript
<motion.div
  initial={{ opacity: 0 }}
  animate={{ opacity: 1 }}
  transition={{ duration: 1 }}
>
```

## 🎯 Features Breakdown

### Document Upload
- Drag-and-drop interface
- Support for PDF, DOCX, TXT
- Real-time file validation
- Progress indicators

### Text Processing
- Character counter
- Minimum length validation
- Auto-resize textarea
- Paste detection

### Summary Generation
- Loading states
- Error handling
- Streaming support (extensible)
- Formatted output

### Audio Features
- Text-to-speech generation
- Audio player controls
- Download capability
- Multi-language support

### User Experience
- Toast notifications
- Smooth transitions
- Loading spinners
- Error messages
- Success feedback

## 🚧 Known Limitations

### Vercel Constraints
1. **Cold Starts**: First request may be slow
2. **Timeout**: 10-second function limit (hobby plan)
3. **Ollama Access**: Need external Ollama instance
4. **File Size**: 4.5MB upload limit

### Workarounds
1. Use Vercel Pro for longer timeouts
2. Host Ollama on separate server
3. Implement chunking for large files
4. Add caching layer

## 🔐 Security Considerations

### Input Validation
```python
# Backend validates file types
if file_type not in ['pdf', 'docx', 'txt']:
    raise HTTPException(400, "Unsupported file type")
```

### CORS Configuration
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Environment Variables
Never commit sensitive data:
```bash
# .env.local
OLLAMA_URL=your_secret_url
OLLAMA_API_KEY=your_api_key
```

## 📊 Performance Optimization

### Frontend
1. **Code Splitting**: Automatic with Next.js
2. **Image Optimization**: Use `next/image`
3. **Lazy Loading**: Dynamic imports
4. **Caching**: SWR or React Query

### Backend
1. **Async Operations**: FastAPI async/await
2. **Connection Pooling**: Reuse connections
3. **Response Compression**: Gzip middleware
4. **Caching**: Redis for summaries

## 🧪 Testing

### Frontend Testing
```bash
# Install testing libraries
npm install -D @testing-library/react jest

# Run tests
npm test
```

### Backend Testing
```bash
# Install pytest
pip install pytest pytest-asyncio

# Run tests
pytest api/test_main.py
```

### Manual Testing Checklist
- [ ] Upload PDF, DOCX, TXT files
- [ ] Test English and Tamil modes
- [ ] Generate summaries
- [ ] Create audio output
- [ ] Download files
- [ ] Test error scenarios
- [ ] Check mobile responsiveness

## 🎨 Customization Examples

### Add New Theme Color
```javascript
// tailwind.config.js
colors: {
  success: {
    600: '#10b981',
  }
}

// Usage
className="bg-success-600"
```

### Create Custom Component
```jsx
// components/CustomButton.js
export default function CustomButton({ children, onClick }) {
  return (
    <motion.button
      whileHover={{ scale: 1.05 }}
      whileTap={{ scale: 0.95 }}
      onClick={onClick}
      className="px-6 py-3 bg-gradient-to-r from-primary-600 to-accent-600 text-white rounded-xl"
    >
      {children}
    </motion.button>
  );
}
```

### Add New API Endpoint
```python
# api/main.py
@app.post("/api/custom")
async def custom_endpoint(data: CustomModel):
    # Your logic
    return {"result": "success"}
```

## 🐛 Troubleshooting

### Build Errors
```bash
# Clear cache
rm -rf .next
npm run build
```

### API Connection Issues
```javascript
// Check API URL in browser console
console.log(process.env.API_URL);
```

### Styling Not Applied
```bash
# Rebuild Tailwind
npm run dev
# Hard refresh browser (Cmd+Shift+R)
```

## 📚 Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Framer Motion](https://www.framer.com/motion/)
- [Vercel Deployment](https://vercel.com/docs)

## 🎓 Learning Resources

### Next.js
- [Next.js Learn](https://nextjs.org/learn)
- [React Documentation](https://react.dev/)

### Tailwind CSS
- [Tailwind Play](https://play.tailwindcss.com/)
- [Tailwind UI](https://tailwindui.com/)

### Animation
- [Framer Motion Examples](https://www.framer.com/motion/examples/)
- [Animation Principles](https://www.youtube.com/watch?v=1MCXG_RBZaI)

## 🚀 Next Steps

1. **Add Authentication**: Implement user accounts
2. **Database Integration**: Store summaries
3. **Advanced Features**: 
   - Document comparison
   - History tracking
   - Favorites
   - Sharing capabilities
4. **Mobile App**: React Native version
5. **Analytics**: Track usage patterns

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

## 📄 License

This project is for educational purposes.

---

**Built with ❤️ using modern web technologies** 🚀
