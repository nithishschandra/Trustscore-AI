# TrustScore Frontend Dashboard

React-based dashboard for TrustScore profile analysis with real-time scoring and visualization.

## Features

- ✅ **Circular Score Meter** - Visual progress indicator with grade and risk level
- ✅ **Radar Chart** - 5-component breakdown visualization
- ✅ **Component Breakdown** - Detailed score cards with progress bars
- ✅ **Profile Analysis Form** - Text input with domain and skills selection
- ✅ **Recommendations** - AI-powered improvement suggestions
- ✅ **Responsive Design** - Mobile-friendly Tailwind CSS layout
- ✅ **Real-time API Integration** - Axios-based backend communication

## Tech Stack

- **React 18** - UI framework
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Chart.js** - Data visualization
- **Axios** - HTTP client
- **React Router** - Navigation

## Installation

```bash
cd frontend
npm install
```

## Development

```bash
npm run dev
```

Server runs at: `http://localhost:3000`

## Build

```bash
npm run build
```

## Components

### ScoreMeter
Circular progress indicator showing:
- Overall score percentage
- Letter grade (A+ to F)
- Risk level badge (Low/Medium/High)

### RadarChart
5-axis radar chart displaying:
- Profile Authenticity (30%)
- Skill Consistency (25%)
- Content Quality (20%)
- AI Risk (15%)
- Behavioral Patterns (10%)

### ComponentBreakdown
Detailed cards for each component with:
- Component icon and name
- Weight percentage
- Score and contribution
- Progress bar visualization

### ProfileForm
Input form with:
- Profile text area (required)
- Domain dropdown (10 options)
- Skills input (comma-separated)
- Submit button with loading state

### Recommendations
Smart suggestions based on:
- Component scores < 0.7
- Specific improvement areas
- Actionable feedback

## API Integration

### Endpoints Used

```javascript
// Calculate comprehensive score
POST /api/trustscore/score/comprehensive/
{
  "text": "Profile text...",
  "claimed_domain": "Software Engineering",
  "claimed_skills": ["Python", "JavaScript"]
}

// Response
{
  "final_score": 0.847,
  "grade": "A",
  "risk_level": "Low",
  "components": {...},
  "recommendations": [...]
}
```

## Usage Example

1. **Enter Profile Text**
   - Minimum 50 words recommended
   - Professional profile description

2. **Select Domain** (Optional)
   - Choose from 10 professional domains
   - Helps with domain alignment scoring

3. **Add Skills** (Optional)
   - Comma-separated list
   - Used for skill consistency check

4. **Click Analyze**
   - Real-time processing
   - Results display in ~1-2 seconds

5. **Review Results**
   - Overall score and grade
   - Component breakdown
   - Recommendations

## Color Coding

### Score Colors
- **Green** (80-100%): Excellent
- **Yellow** (60-79%): Good
- **Red** (0-59%): Needs Improvement

### Risk Levels
- **Low**: Green badge
- **Medium**: Yellow badge
- **High**: Red badge

## Responsive Breakpoints

- **Mobile**: < 768px (1 column)
- **Tablet**: 768px - 1024px (2 columns)
- **Desktop**: > 1024px (3 columns)

## File Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── ScoreMeter.jsx
│   │   ├── RadarChart.jsx
│   │   ├── ComponentBreakdown.jsx
│   │   ├── ProfileForm.jsx
│   │   └── Recommendations.jsx
│   ├── pages/
│   │   └── TrustScoreDashboard.jsx
│   ├── services/
│   │   └── trustscoreApi.js
│   ├── App.jsx
│   └── main.jsx
├── package.json
└── README.md
```

## Environment Variables

Create `.env` file:

```env
VITE_API_URL=http://localhost:8000
```

## Troubleshooting

### CORS Issues
Ensure backend has CORS enabled for `http://localhost:3000`

### API Connection Failed
- Check backend is running on port 8000
- Verify JWT token in localStorage
- Check network tab for errors

### Chart Not Rendering
- Ensure Chart.js is properly installed
- Check console for registration errors

## Screenshots

### Dashboard View
- Left: Profile input form
- Right: Score meter, radar chart, breakdown

### Mobile View
- Stacked single-column layout
- Touch-friendly controls

## Performance

- **Initial Load**: < 1s
- **Analysis Time**: 1-2s
- **Chart Render**: < 500ms
- **Bundle Size**: ~200KB (gzipped)

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## License

Part of TrustScore project
