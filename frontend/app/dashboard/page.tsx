"use client";

import { useEffect, useState } from "react";
import { Shield, Upload, AlertTriangle, TrendingUp } from "lucide-react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import Link from "next/link";

export default function DashboardPage() {
  const [stats, setStats] = useState({
    totalAnalyzed: 0,
    criticalThreats: 0,
    highRisk: 0,
    fraudPrevented: 0,
  });

  const [recentAnalyses, setRecentAnalyses] = useState<any[]>([]);

  useEffect(() => {
    // Fetch dashboard data
    // This would be replaced with actual API calls
    setStats({
      totalAnalyzed: 156,
      criticalThreats: 23,
      highRisk: 45,
      fraudPrevented: 12,
    });

    setRecentAnalyses([
      { id: "1", filename: "banking_app.apk", status: "completed", risk: "critical" },
      { id: "2", filename: "investment.apk", status: "completed", risk: "high" },
      { id: "3", filename: "utility.apk", status: "processing", risk: "unknown" },
    ]);
  }, []);

  return (
    <div className="min-h-screen bg-slate-50">
      <nav className="bg-white border-b">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-2">
            <Shield className="h-8 w-8 text-blue-600" />
            <Link href="/" className="text-2xl font-bold text-slate-900">OMEGA-X</Link>
          </div>
          <div className="flex items-center space-x-4">
            <Link href="/upload" className="text-slate-600 hover:text-slate-900">
              Upload
            </Link>
            <Link href="/reports" className="text-slate-600 hover:text-slate-900">
              Reports
            </Link>
            <Button variant="outline">Logout</Button>
          </div>
        </div>
      </nav>

      <main className="container mx-auto px-4 py-8">
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-bold text-slate-900">Dashboard</h1>
            <p className="text-slate-600">Fraud intelligence overview</p>
          </div>
          <Link href="/upload">
            <Button>
              <Upload className="h-4 w-4 mr-2" />
              Upload APK
            </Button>
          </Link>
        </div>

        <div className="grid md:grid-cols-4 gap-6 mb-8">
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Total Analyzed</CardTitle>
              <Shield className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stats.totalAnalyzed}</div>
              <p className="text-xs text-muted-foreground">APKs analyzed</p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Critical Threats</CardTitle>
              <AlertTriangle className="h-4 w-4 text-red-600" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold text-red-600">{stats.criticalThreats}</div>
              <p className="text-xs text-muted-foreground">Requires immediate action</p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">High Risk</CardTitle>
              <TrendingUp className="h-4 w-4 text-orange-600" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold text-orange-600">{stats.highRisk}</div>
              <p className="text-xs text-muted-foreground">Elevated risk level</p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Fraud Prevented</CardTitle>
              <Shield className="h-4 w-4 text-green-600" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold text-green-600">{stats.fraudPrevented}</div>
              <p className="text-xs text-muted-foreground">Campaigns disrupted</p>
            </CardContent>
          </Card>
        </div>

        <Card>
          <CardHeader>
            <CardTitle>Recent Analyses</CardTitle>
            <CardDescription>Latest APK analysis results</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {recentAnalyses.map((analysis) => (
                <Link
                  href={`/analysis/${analysis.id}`}
                  key={analysis.id}
                  className="flex items-center justify-between p-4 border border-slate-200 rounded-lg hover:border-blue-500 hover:bg-slate-50 transition duration-200 cursor-pointer block"
                >
                  <div>
                    <p className="font-semibold text-slate-800">{analysis.filename}</p>
                    <p className="text-xs text-slate-500 capitalize">{analysis.status}</p>
                  </div>
                  <div
                    className={`px-3 py-1 rounded-full text-xs font-semibold uppercase ${
                      analysis.risk === "critical"
                        ? "bg-red-100 text-red-800 border border-red-200"
                        : analysis.risk === "high"
                        ? "bg-orange-100 text-orange-800 border border-orange-200"
                        : "bg-gray-100 text-gray-800 border border-gray-200"
                    }`}
                  >
                    {analysis.risk}
                  </div>
                </Link>
              ))}
            </div>
          </CardContent>
        </Card>
      </main>
    </div>
  );
}
