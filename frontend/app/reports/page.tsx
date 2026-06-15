"use client";

import { useState } from "react";
import { Shield, FileText, Search, Filter, AlertTriangle, ArrowRight, ArrowLeft } from "lucide-react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import Link from "next/link";
import { useRouter } from "next/navigation";

export default function ReportsPage() {
  const router = useRouter();
  const [searchId, setSearchId] = useState("");
  const [filterLevel, setFilterLevel] = useState("all");

  const reports = [
    { id: "1", filename: "banking_app.apk", date: "2026-06-14", risk: "critical", intent: "OTP Theft", loss: "₹25,00,000" },
    { id: "2", filename: "investment.apk", date: "2026-06-13", risk: "high", intent: "Credential Theft", loss: "₹8,50,000" },
    { id: "3", filename: "utility.apk", date: "2026-06-11", risk: "medium", intent: "Spyware", loss: "₹1,20,000" },
  ];

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchId.trim()) {
      router.push(`/analysis/${searchId.trim()}`);
    }
  };

  const filteredReports = reports.filter(r => filterLevel === "all" || r.risk === filterLevel);

  return (
    <div className="min-h-screen bg-slate-950 text-white pb-12">
      {/* Navbar */}
      <nav className="border-b border-slate-900 bg-slate-950/80 backdrop-blur-md sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <Link href="/dashboard" className="hover:opacity-85 transition">
              <div className="flex items-center gap-2">
                <Shield className="h-7 w-7 text-blue-500" />
                <span className="text-xl font-bold tracking-tight">OMEGA-X</span>
              </div>
            </Link>
          </div>
          <div className="flex items-center space-x-4">
            <Link href="/dashboard">
              <Button variant="ghost" className="text-slate-400 hover:text-white hover:bg-slate-900">
                <ArrowLeft className="h-4 w-4 mr-2" /> Back
              </Button>
            </Link>
          </div>
        </div>
      </nav>

      {/* Hero Header */}
      <main className="container mx-auto px-4 py-8">
        <div className="mb-8">
          <h1 className="text-3xl font-extrabold tracking-tight text-white mb-2">Threat Reports</h1>
          <p className="text-slate-400">
            Access and manage generated executive, technical, and SOC reports.
          </p>
        </div>

        {/* Action controls */}
        <div className="grid md:grid-cols-3 gap-6 mb-8">
          {/* Search Bar */}
          <Card className="border-slate-900 bg-slate-900/40 backdrop-blur-sm md:col-span-2">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-semibold text-slate-300">Lookup Report by APK ID</CardTitle>
            </CardHeader>
            <CardContent>
              <form onSubmit={handleSearch} className="flex gap-2">
                <div className="relative flex-grow">
                  <Search className="absolute left-3.5 top-3 h-4 w-4 text-slate-500" />
                  <input
                    type="text"
                    placeholder="Enter APK ID (e.g., 60c72b2f9b1d8e2b8c8b4567)"
                    value={searchId}
                    onChange={(e) => setSearchId(e.target.value)}
                    className="w-full pl-10 pr-4 py-2 bg-slate-950/60 border border-slate-800 rounded-lg text-white placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-blue-500/50 focus:border-blue-500 transition"
                  />
                </div>
                <Button type="submit" className="bg-blue-600 hover:bg-blue-500 text-white font-semibold px-6">
                  Search
                </Button>
              </form>
            </CardContent>
          </Card>

          {/* Filter Card */}
          <Card className="border-slate-900 bg-slate-900/40 backdrop-blur-sm">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-semibold text-slate-300 flex items-center gap-2">
                <Filter className="h-4 w-4 text-slate-400" /> Filter by Risk Level
              </CardTitle>
            </CardHeader>
            <CardContent>
              <select
                value={filterLevel}
                onChange={(e) => setFilterLevel(e.target.value)}
                className="w-full px-4 py-2 bg-slate-950/60 border border-slate-800 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500/50 focus:border-blue-500 transition"
              >
                <option value="all">All Threat Levels</option>
                <option value="critical">Critical Risk</option>
                <option value="high">High Risk</option>
                <option value="medium">Medium Risk</option>
                <option value="low">Low Risk</option>
              </select>
            </CardContent>
          </Card>
        </div>

        {/* Reports List */}
        <Card className="border-slate-900 bg-slate-900/20">
          <CardHeader>
            <CardTitle>Recent Threat Reports</CardTitle>
            <CardDescription className="text-slate-500">Select a report to view full security forensic details</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {filteredReports.map((report) => {
                const riskColor = 
                  report.risk === "critical" ? "text-red-400 bg-red-500/10 border-red-500/20" :
                  report.risk === "high" ? "text-orange-400 bg-orange-500/10 border-orange-500/20" :
                  "text-yellow-400 bg-yellow-500/10 border-yellow-500/20";

                return (
                  <div
                    key={report.id}
                    className="flex flex-col md:flex-row md:items-center justify-between p-5 border border-slate-900 bg-slate-900/40 rounded-xl gap-4 hover:border-slate-800 transition group"
                  >
                    <div className="flex items-start gap-4">
                      <div className="h-10 w-10 rounded-lg bg-blue-500/10 border border-blue-500/20 flex items-center justify-center shrink-0">
                        <FileText className="h-5 w-5 text-blue-400" />
                      </div>
                      <div>
                        <h3 className="font-bold text-white group-hover:text-blue-400 transition">{report.filename}</h3>
                        <p className="text-xs text-slate-500 mt-1">
                          Date: {report.date} • Intent: {report.intent} • Projected Loss: {report.loss}
                        </p>
                      </div>
                    </div>
                    
                    <div className="flex items-center gap-4">
                      <span className={`px-2.5 py-0.5 rounded-full text-xs font-semibold uppercase border ${riskColor}`}>
                        {report.risk}
                      </span>
                      <Link href={`/analysis/${report.id}`}>
                        <Button variant="ghost" className="text-slate-400 hover:text-white hover:bg-slate-800 group-hover:translate-x-0.5 transition-all">
                          View Report <ArrowRight className="h-4 w-4 ml-2" />
                        </Button>
                      </Link>
                    </div>
                  </div>
                );
              })}
            </div>
          </CardContent>
        </Card>
      </main>
    </div>
  );
}
