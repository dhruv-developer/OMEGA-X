import Link from "next/link";
import { Shield, Upload, BarChart3, FileText } from "lucide-react";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-blue-900 to-slate-900">
      <nav className="border-b border-white/10 backdrop-blur-sm">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-2">
            <Shield className="h-8 w-8 text-blue-400" />
            <span className="text-2xl font-bold text-white">OMEGA-X</span>
          </div>
          <div className="flex items-center space-x-4">
            <Link href="/auth/login" className="text-white/80 hover:text-white transition">
              Login
            </Link>
            <Link
              href="/auth/register"
              className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg transition"
            >
              Register
            </Link>
          </div>
        </div>
      </nav>

      <main className="container mx-auto px-4 py-20">
        <div className="text-center max-w-4xl mx-auto">
          <h1 className="text-6xl font-bold text-white mb-6">
            AI-Powered Fraud Intelligence
          </h1>
          <p className="text-xl text-white/80 mb-12">
            Transform Android APKs into actionable banking fraud intelligence.
            Detect threats before they impact your customers.
          </p>

          <div className="grid md:grid-cols-3 gap-6 mb-12">
            <Link
              href="/dashboard"
              className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6 hover:bg-white/20 transition group"
            >
              <BarChart3 className="h-12 w-12 text-blue-400 mb-4 group-hover:scale-110 transition" />
              <h3 className="text-xl font-semibold text-white mb-2">Dashboard</h3>
              <p className="text-white/70">
                View analysis results, risk forecasts, and threat intelligence
              </p>
            </Link>

            <Link
              href="/upload"
              className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6 hover:bg-white/20 transition group"
            >
              <Upload className="h-12 w-12 text-blue-400 mb-4 group-hover:scale-110 transition" />
              <h3 className="text-xl font-semibold text-white mb-2">Upload APK</h3>
              <p className="text-white/70">
                Submit Android applications for comprehensive fraud analysis
              </p>
            </Link>

            <Link
              href="/reports"
              className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-xl p-6 hover:bg-white/20 transition group"
            >
              <FileText className="h-12 w-12 text-blue-400 mb-4 group-hover:scale-110 transition" />
              <h3 className="text-xl font-semibold text-white mb-2">Reports</h3>
              <p className="text-white/70">
                Access executive, technical, and SOC reports
              </p>
            </Link>
          </div>

          <div className="bg-white/5 backdrop-blur-sm border border-white/10 rounded-xl p-8">
            <h2 className="text-2xl font-semibold text-white mb-4">
              Core Capabilities
            </h2>
            <div className="grid md:grid-cols-2 gap-4 text-left">
              <div className="flex items-start space-x-3">
                <div className="w-2 h-2 bg-blue-400 rounded-full mt-2" />
                <div>
                  <h4 className="text-white font-medium">Fraud Intent Intelligence</h4>
                  <p className="text-white/60 text-sm">
                    Understand attacker objectives and techniques
                  </p>
                </div>
              </div>
              <div className="flex items-start space-x-3">
                <div className="w-2 h-2 bg-blue-400 rounded-full mt-2" />
                <div>
                  <h4 className="text-white font-medium">Banking Fraud Simulation</h4>
                  <p className="text-white/60 text-sm">
                    Simulate real-world fraud scenarios
                  </p>
                </div>
              </div>
              <div className="flex items-start space-x-3">
                <div className="w-2 h-2 bg-blue-400 rounded-full mt-2" />
                <div>
                  <h4 className="text-white font-medium">Financial Risk Forecasting</h4>
                  <p className="text-white/60 text-sm">
                    Estimate potential financial losses
                  </p>
                </div>
              </div>
              <div className="flex items-start space-x-3">
                <div className="w-2 h-2 bg-blue-400 rounded-full mt-2" />
                <div>
                  <h4 className="text-white font-medium">Campaign Attribution</h4>
                  <p className="text-white/60 text-sm">
                    Track fraud campaigns and threat actors
                  </p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
