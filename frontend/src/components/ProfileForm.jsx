import React, { useState } from 'react'

const ProfileForm = ({ onAnalyze, loading, analysisStage }) => {
  const [formData, setFormData] = useState({
    text: '',
    claimed_domain: '',
    claimed_skills: ''
  })

  const wordCount = formData.text.trim().split(/\s+/).filter(w => w).length
  const isValid = wordCount >= 20

  const handleSubmit = (e) => {
    e.preventDefault()
    const skills = formData.claimed_skills
      .split(',')
      .map(s => s.trim())
      .filter(s => s)
    
    onAnalyze({
      text: formData.text,
      claimed_domain: formData.claimed_domain || null,
      claimed_skills: skills
    })
  }

  const domains = [
    'Software Engineering',
    'Data Science',
    'Web Development',
    'DevOps',
    'Mobile Development',
    'Cybersecurity',
    'Database',
    'AI/ML',
    'Project Management',
    'UI/UX'
  ]

  const stages = [
    { icon: '🔍', text: 'Analyzing text patterns...' },
    { icon: '🧠', text: 'Running AI verification...' },
    { icon: '✨', text: 'Generating trust score...' }
  ]

  return (
    <form onSubmit={handleSubmit} className="glass-card-dark p-6 rounded-lg shadow-lg hover-lift">
      <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2">
        <span className="text-3xl">🛡️</span>
        Profile Analysis
      </h2>
      
      <div className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Profile Text *
          </label>
          <textarea
            value={formData.text}
            onChange={(e) => setFormData({ ...formData, text: e.target.value })}
            className="dark-input w-full px-4 py-3 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent"
            rows="8"
            placeholder="Enter your professional profile text here..."
            required
            disabled={loading}
          />
          <div className="flex justify-between items-center mt-1">
            <p className="text-xs text-gray-400">
              Minimum 20 words required
            </p>
            <p className={`text-xs font-semibold ${wordCount >= 20 ? 'text-green-400' : 'text-red-400'}`}>
              {wordCount} words
            </p>
          </div>
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Claimed Domain
          </label>
          <select
            value={formData.claimed_domain}
            onChange={(e) => setFormData({ ...formData, claimed_domain: e.target.value })}
            className="dark-input w-full px-4 py-3 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent"
            disabled={loading}
          >
            <option value="">Select domain (optional)</option>
            {domains.map(domain => (
              <option key={domain} value={domain}>{domain}</option>
            ))}
          </select>
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Claimed Skills
          </label>
          <input
            type="text"
            value={formData.claimed_skills}
            onChange={(e) => setFormData({ ...formData, claimed_skills: e.target.value })}
            className="dark-input w-full px-4 py-3 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent"
            placeholder="Python, JavaScript, React, Django (comma-separated)"
            disabled={loading}
          />
        </div>

        {loading && analysisStage !== null && (
          <div className="bg-purple-500/10 border border-purple-500/30 rounded-lg p-4">
            <div className="flex items-center gap-3">
              <span className="text-3xl animate-pulse">{stages[analysisStage]?.icon}</span>
              <span className="text-purple-200 font-medium">{stages[analysisStage]?.text}</span>
            </div>
          </div>
        )}

        <button
          type="submit"
          disabled={loading || !isValid}
          className="w-full bg-gradient-to-r from-purple-600 to-indigo-600 text-white py-3 px-6 rounded-lg font-semibold hover:from-purple-700 hover:to-indigo-700 disabled:from-gray-600 disabled:to-gray-700 disabled:cursor-not-allowed transition-all shadow-lg hover:shadow-xl hover:scale-105"
        >
          {loading ? (
            <span className="flex items-center justify-center gap-2">
              <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
              </svg>
              Analyzing...
            </span>
          ) : (
            'Analyze Profile'
          )}
        </button>
      </div>
    </form>
  )
}

export default ProfileForm
