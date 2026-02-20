import React, { useState, useEffect } from 'react'
import ScoreMeter from '../components/ScoreMeter'
import RadarChart from '../components/RadarChart'
import ComponentBreakdown from '../components/ComponentBreakdown'
import ProfileForm from '../components/ProfileForm'
import Recommendations from '../components/Recommendations'
import { calculateComprehensiveScore } from '../services/trustscoreApi'

const TrustScoreDashboard = () => {
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [animatedScore, setAnimatedScore] = useState(0)
  const [scanHistory, setScanHistory] = useState([])
  const [analysisStage, setAnalysisStage] = useState(null)

  const handleAnalyze = async (data) => {
    setLoading(true)
    setError(null)
    setAnimatedScore(0)
    setResult(null)
    
    try {
      setAnalysisStage(0)
      await new Promise(resolve => setTimeout(resolve, 1000))
      
      setAnalysisStage(1)
      await new Promise(resolve => setTimeout(resolve, 1000))
      
      setAnalysisStage(2)
      const response = await calculateComprehensiveScore(data)
      await new Promise(resolve => setTimeout(resolve, 800))
      
      setResult(response)
      setScanHistory(prev => [{
        timestamp: new Date().toISOString(),
        score: response.final_score,
        grade: response.grade,
        riskLevel: response.risk_level
      }, ...prev.slice(0, 4)])
    } catch (err) {
      setError(err.response?.data?.error || err.message || 'Failed to analyze profile. Please check your connection and try again.')
    } finally {
      setLoading(false)
      setAnalysisStage(null)
    }
  }

  useEffect(() => {
    if (result && animatedScore < result.final_score) {
      const timer = setTimeout(() => {
        setAnimatedScore(prev => Math.min(prev + 1, result.final_score))
      }, 20)
      return () => clearTimeout(timer)
    }
  }, [result, animatedScore])

  const getScoreColor = (score) => {
    if (score >= 80) return 'text-green-400'
    if (score >= 65) return 'text-yellow-400'
    return 'text-red-400'
  }

  const getScoreBg = (score) => {
    if (score >= 80) return 'from-green-500 to-emerald-600'
    if (score >= 65) return 'from-yellow-500 to-orange-600'
    return 'from-red-500 to-rose-600'
  }

  const getWhyThisScore = (score) => {
    if (score < 60) {
      return [
        '⚠️ Profile length is below recommended minimum',
        '🔴 Limited verifiable information detected',
        '⚡ Inconsistencies found in skill claims',
        '🚨 High risk indicators present'
      ]
    } else if (score >= 60 && score <= 80) {
      return [
        '✅ Basic authenticity checks passed',
        '📝 Profile could benefit from more details',
        '💡 Add specific project examples to improve score',
        '🎯 Include measurable achievements'
      ]
    } else {
      return [
        '🌟 Strong authenticity signals detected',
        '✨ Comprehensive profile with verifiable details',
        '🏆 Excellent skill-to-experience alignment',
        '💪 Low risk indicators across all checks'
      ]
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 py-8 px-4">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-5xl font-bold text-white mb-3 tracking-tight">
            <span className="text-6xl" style={{ color: '#00adb5' }}>🛡️</span> TrustScore AI
          </h1>
          <p className="text-purple-200 text-lg">
            Advanced Profile Authenticity Analysis
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <div className="lg:col-span-1 space-y-6">
            <ProfileForm onAnalyze={handleAnalyze} loading={loading} analysisStage={analysisStage} />
            
            {error && (
              <div className="glass-card border-l-4 border-red-500 p-4 animate-shake">
                <div className="flex items-center gap-2 mb-2">
                  <span className="text-2xl">❌</span>
                  <h4 className="text-red-200 font-bold">Analysis Failed</h4>
                </div>
                <p className="text-red-200 text-sm">{error}</p>
                <button 
                  onClick={() => setError(null)}
                  className="mt-3 text-xs text-red-300 hover:text-red-100 underline"
                >
                  Dismiss
                </button>
              </div>
            )}

            {scanHistory.length > 0 && (
              <div className="glass-card p-6">
                <h3 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
                  📜 Recent Scans
                </h3>
                <div className="space-y-3">
                  {scanHistory.map((scan, idx) => (
                    <div key={idx} className="bg-white/5 rounded-lg p-3 border border-white/10">
                      <div className="flex justify-between items-center">
                        <span className={`text-2xl font-bold ${getScoreColor(scan.score)}`}>
                          {scan.score}
                        </span>
                        <span className="text-xs text-purple-200">
                          {new Date(scan.timestamp).toLocaleTimeString()}
                        </span>
                      </div>
                      <div className="text-sm text-purple-300 mt-1">
                        {scan.grade} • {scan.riskLevel}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>

          <div className="lg:col-span-2">
            {loading ? (
              <div className="glass-card p-12 text-center">
                <div className="spinner mx-auto mb-6"></div>
                <h3 className="text-2xl font-semibold text-white mb-2">
                  Analyzing Profile...
                </h3>
                <p className="text-purple-200">
                  Running AI authenticity checks
                </p>
              </div>
            ) : result ? (
              <div className="space-y-8">
                <div className="glass-card p-10 text-center relative overflow-hidden hover-lift result-reveal">
                  <div className={`absolute inset-0 bg-gradient-to-br ${getScoreBg(result.final_score)} opacity-10`}></div>
                  <h2 className="text-2xl font-bold text-white mb-6 relative z-10">
                    Overall TrustScore
                  </h2>
                  <div className="relative z-10">
                    <div className={`text-8xl font-black mb-4 ${getScoreColor(animatedScore)} transition-colors`}>
                      {animatedScore}
                    </div>
                    <div className="text-3xl font-bold text-white mb-2">
                      {result.grade}
                    </div>
                    <div className="inline-block px-6 py-2 rounded-full bg-white/10 backdrop-blur-sm border border-white/20 mb-4">
                      <span className="text-purple-200 font-semibold">
                        {result.risk_level} Risk
                      </span>
                    </div>
                    {result.explanation && (
                      <p className="text-purple-200 text-sm mt-4 max-w-2xl mx-auto leading-relaxed">
                        🧠 {result.explanation}
                      </p>
                    )}
                  </div>
                </div>

                <div className="glass-card p-8 hover-lift glow-card result-reveal" style={{ animationDelay: '0.2s' }}>
                  <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2">
                    🤔 Why This Score?
                  </h2>
                  <div className="space-y-3">
                    {getWhyThisScore(result.final_score).map((reason, idx) => (
                      <div 
                        key={idx} 
                        className="flex items-start gap-3 bg-white/5 rounded-lg p-4 border border-white/10 hover:bg-white/10 transition-all"
                      >
                        <span className="text-lg mt-0.5">{reason.split(' ')[0]}</span>
                        <p className="text-purple-200 text-sm leading-relaxed">
                          {reason.split(' ').slice(1).join(' ')}
                        </p>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="glass-card p-8 hover-lift result-reveal" style={{ animationDelay: '0.4s' }}>
                  <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2">
                    ⚠️ Risk Breakdown
                  </h2>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {Object.entries(result.components || {}).map(([key, value]) => (
                      <div key={key} className="bg-white/5 rounded-lg p-4 border border-white/10 hover:bg-white/10 transition-all">
                        <div className="text-sm text-purple-300 mb-2 capitalize font-medium">
                          {key.replace(/_/g, ' ')}
                        </div>
                        <div className="flex items-center gap-3">
                          <div className="flex-1 bg-white/10 rounded-full h-3">
                            <div 
                              className={`h-3 rounded-full bg-gradient-to-r ${getScoreBg(value.score)} transition-all duration-1000`}
                              style={{ width: `${value.score}%` }}
                            ></div>
                          </div>
                          <span className={`text-xl font-bold ${getScoreColor(value.score)} min-w-[3rem] text-right`}>
                            {value.score}
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="glass-card p-8">
                  <h2 className="text-2xl font-bold text-white mb-6">
                    📊 Component Analysis
                  </h2>
                  <RadarChart components={result.components} />
                </div>

                <div className="glass-card p-8">
                  <h2 className="text-2xl font-bold text-white mb-6">
                    🔍 Detailed Breakdown
                  </h2>
                  <ComponentBreakdown components={result.components} />
                </div>

                {result.recommendations && (
                  <Recommendations recommendations={result.recommendations} />
                )}
              </div>
            ) : (
              <div className="glass-card p-16 text-center">
                <div className="text-8xl mb-6">🎯</div>
                <h3 className="text-3xl font-bold text-white mb-3">
                  Ready to Analyze
                </h3>
                <p className="text-purple-200 text-lg">
                  Enter profile information and click "Analyze Profile"
                </p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

export default TrustScoreDashboard
