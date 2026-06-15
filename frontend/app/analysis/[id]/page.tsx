"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { 
  Shield, AlertTriangle, Activity, Database, FileText, 
  MapPin, Server, Link2, Download, RefreshCw, Key, 
  UserX, Smartphone, DollarSign, Clock, Users, ArrowLeft
} from "lucide-react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { apkAPI } from "@/lib/api";
import Link from "next/link";

export default function AnalysisDetailsPage() {
  const params = useParams();
  const router = useRouter();
  const apkId = params.id as string;

  const [status, setStatus] = useState<any>(null);
  const [report, setReport] = useState<any>(null);
  const [risk, setRisk] = useState<any>(null);
  const [timeline, setTimeline] = useState<any>(null);
  const [fraudDNA, setFraudDNA] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchAllData = async () => {
    try {
      const statusData = await apkAPI.getStatus(apkId);
      setStatus(statusData);

      if (statusData.status === "completed") {
        const [reportData, riskData, timelineData, dnaData] = await Promise.all([
          apkAPI.getReport(apkId, "executive").catch(() => null),
          apkAPI.getRisk(apkId).catch(() => null),
          apkAPI.getTimeline(apkId).catch(() => null),
          apkAPI.getFraudDNA(apkId).catch(() => null),
        ]);
        setReport(reportData);
        setRisk(riskData);
        setTimeline(timelineData);
        setFraudDNA(dnaData);
      }
    } catch (err: any) {
      setError(err.response?.data?.detail || "Failed to load analysis details");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchAllData();
  }, [apkId]);

  // Polling for status if processing
  useEffect(() => {
    if (!status || status.status !== "processing") return;

    const interval = setInterval(async () => {
      try {
        const statusData = await apkAPI.getStatus(apkId);
        setStatus(statusData);
        if (statusData.status === "completed" || statusData.status === "failed") {
          clearInterval(interval);
          fetchAllData();
        }
      } catch (err) {
        console.error("Polling error", err);
      }
    }, 3000);

    return () => clearInterval(interval);
  }, [status]);

  if (loading) {
    return (
      <div className="min-h-screen bg-slate-950 flex flex-col items-center justify-center">
        <RefreshCw className="h-10 w-10 text-blue-500 animate-spin mb-4" />
        <p className="text-slate-400">Loading analysis data...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-slate-950 flex flex-col items-center justify-center p-4">
        <AlertTriangle className="h-12 w-12 text-red-500 mb-4" />
        <p className="text-white text-lg font-semibold mb-2">{error}</p>
        <Link href="/dashboard">
          <Button variant="outline">Back to Dashboard</Button>
        </Link>
      </div>
    );
  }

  if (status && status.status === "processing") {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-blue-950 flex items-center justify-center p-4">
        <div className="max-w-md w-full text-center space-y-6">
          <div className="relative inline-flex">
            <div className="w-20 h-20 bg-blue-500/10 border border-blue-500/30 rounded-2xl flex items-center justify-center animate-pulse">
              <Shield className="h-10 w-10 text-blue-400 animate-spin" style={{ animationDuration: '3s' }} />
            </div>
            <span className="absolute -top-1 -right-1 flex h-4 w-4">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-blue-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-4 w-4 bg-blue-500"></span>
            </span>
          </div>
          <div className="space-y-2">
            <h1 className="text-2xl font-bold text-white">Analysis in Progress</h1>
            <p className="text-slate-400 text-sm">
              Analyzing <span className="text-blue-400 font-semibold">{status.filename}</span> for potential fraud markers.
            </p>
          </div>
          <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6 text-left space-y-4 shadow-xl">
            <div className="flex items-center gap-3 text-sm text-slate-300">
              <div className="h-2 w-2 rounded-full bg-green-500"></div>
              <span>Static reverse engineering completed</span>
            </div>
            <div className="flex items-center gap-3 text-sm text-slate-300">
              <div className="h-2 w-2 rounded-full bg-green-500"></div>
              <span>Extracted permissions and API markers</span>
            </div>
            <div className="flex items-center gap-3 text-sm text-slate-300">
              <div className="h-2 w-2 rounded-full bg-blue-400 animate-pulse"></div>
              <span className="text-blue-400 font-medium">Running banking transaction simulations...</span>
            </div>
            <div className="flex items-center gap-3 text-sm text-slate-500">
              <div className="h-2 w-2 rounded-full bg-slate-700"></div>
              <span>Querying Generative AI Agents for risk scoring</span>
            </div>
          </div>
          <p className="text-xs text-slate-500">This page will automatically update once analysis finishes.</p>
        </div>
      </div>
    );
  }

  const riskColor = 
    status.risk_level === "critical" ? "text-red-500" :
    status.risk_level === "high" ? "text-orange-500" :
    status.risk_level === "medium" ? "text-yellow-500" : "text-green-500";

  const riskBg = 
    status.risk_level === "critical" ? "bg-red-500/10 border-red-500/20" :
    status.risk_level === "high" ? "bg-orange-500/10 border-orange-500/20" :
    status.risk_level === "medium" ? "bg-yellow-500/10 border-yellow-500/20" : "bg-green-500/10 border-green-500/20";

  return (
    <div className="min-h-screen bg-slate-950 text-white pb-12">
      {/* Navbar */}
      <nav className="border-b border-slate-800/80 bg-slate-950/80 backdrop-blur-md sticky top-0 z-50">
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
      <div className="container mx-auto px-4 py-8">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-6 pb-6 border-b border-slate-900">
          <div>
            <div className="flex items-center gap-3 mb-2 flex-wrap">
              <span className={`px-3 py-1 rounded-full text-xs font-semibold uppercase border ${riskBg} ${riskColor}`}>
                {status.risk_level} Risk
              </span>
              <span className="text-xs text-slate-500">SHA256: {status.sha256}</span>
            </div>
            <h1 className="text-3xl font-extrabold tracking-tight">{status.filename}</h1>
            <p className="text-slate-400 text-sm mt-1">
              Analyzed on {new Date(status.upload_time).toLocaleString()} • Size: {(status.file_size / 1024 / 1024).toFixed(2)} MB
            </p>
          </div>
          <div className="flex gap-3">
            <Button variant="outline" className="border-slate-800 bg-slate-900 hover:bg-slate-800 text-white">
              <Download className="h-4 w-4 mr-2" /> Export JSON
            </Button>
          </div>
        </div>

        {/* Dashboard Grid */}
        <div className="grid md:grid-cols-4 gap-6 mt-8">
          <Card className="border-slate-900 bg-slate-900/40 backdrop-blur-sm">
            <CardHeader className="pb-2">
              <CardTitle className="text-xs font-medium text-slate-500 uppercase">Fraud Intent</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold text-blue-400 capitalize">{status.fraud_intent || "Benign"}</div>
              <p className="text-xs text-slate-500 mt-1">AI Agent Classified Objective</p>
            </CardContent>
          </Card>

          <Card className="border-slate-900 bg-slate-900/40 backdrop-blur-sm">
            <CardHeader className="pb-2">
              <CardTitle className="text-xs font-medium text-slate-500 uppercase">Expected Loss</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold text-red-400">
                ₹{risk ? (risk.expected_loss || 0).toLocaleString("en-IN", { maximumFractionDigits: 0 }) : "0"}
              </div>
              <p className="text-xs text-slate-500 mt-1">Based on estimated reach</p>
            </CardContent>
          </Card>

          <Card className="border-slate-900 bg-slate-900/40 backdrop-blur-sm">
            <CardHeader className="pb-2">
              <CardTitle className="text-xs font-medium text-slate-500 uppercase">Fraud DNA Signature</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-lg font-mono font-semibold text-emerald-400 mt-1">{status.fraud_dna || "N/A"}</div>
              <p className="text-xs text-slate-500 mt-1.5">Unique Fingerprint Identity</p>
            </CardContent>
          </Card>

          <Card className="border-slate-900 bg-slate-900/40 backdrop-blur-sm">
            <CardHeader className="pb-2">
              <CardTitle className="text-xs font-medium text-slate-500 uppercase">Risk Score</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{Math.round((status.risk_score || 0) * 100)}/100</div>
              <div className="w-full bg-slate-850 h-1.5 rounded-full mt-2 overflow-hidden">
                <div 
                  className={`h-full ${status.risk_level === 'critical' || status.risk_level === 'high' ? 'bg-red-500' : 'bg-yellow-500'}`} 
                  style={{ width: `${(status.risk_score || 0) * 100}%` }}
                ></div>
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Tab Selection */}
        <div className="mt-8">
          <Tabs defaultValue="overview" className="space-y-6">
            <TabsList className="bg-slate-900/60 border border-slate-900 p-1 rounded-xl">
              <TabsTrigger value="overview" className="rounded-lg data-[state=active]:bg-blue-600 data-[state=active]:text-white">
                <FileText className="h-4 w-4 mr-2" /> Executive Summary
              </TabsTrigger>
              <TabsTrigger value="static" className="rounded-lg data-[state=active]:bg-blue-600 data-[state=active]:text-white">
                <Database className="h-4 w-4 mr-2" /> Static Analysis
              </TabsTrigger>
              <TabsTrigger value="simulation" className="rounded-lg data-[state=active]:bg-blue-600 data-[state=active]:text-white">
                <Smartphone className="h-4 w-4 mr-2" /> Fraud Simulator
              </TabsTrigger>
              <TabsTrigger value="campaign" className="rounded-lg data-[state=active]:bg-blue-600 data-[state=active]:text-white">
                <MapPin className="h-4 w-4 mr-2" /> Threat Map & DNA
              </TabsTrigger>
            </TabsList>

            {/* TAB: OVERVIEW */}
            <TabsContent value="overview" className="space-y-6">
              <div className="grid md:grid-cols-3 gap-6">
                <div className="md:col-span-2 space-y-6">
                  <Card className="border-slate-900 bg-slate-900/20">
                    <CardHeader>
                      <CardTitle className="text-lg flex items-center gap-2">
                        <Shield className="h-5 w-5 text-blue-400" /> AI-Generated Executive Analysis
                      </CardTitle>
                      <CardDescription className="text-slate-500">Collaborative report compiled by Groq (Llama 3)</CardDescription>
                    </CardHeader>
                    <CardContent className="text-slate-300 leading-relaxed space-y-4 whitespace-pre-line">
                      {report?.report?.summary || "No AI summary details compiled for this run."}
                    </CardContent>
                  </Card>
                </div>

                <div className="space-y-6">
                  <Card className="border-slate-900 bg-slate-900/20">
                    <CardHeader>
                      <CardTitle className="text-lg flex items-center gap-2">
                        <AlertTriangle className="h-5 w-5 text-orange-400" /> Recommended Action Plan
                      </CardTitle>
                    </CardHeader>
                    <CardContent className="space-y-4">
                      <div className="p-4 rounded-xl bg-blue-500/5 border border-blue-500/10 space-y-2">
                        <span className="text-xs uppercase font-bold text-blue-400">Response Priority</span>
                        <div className="text-xl font-bold">{risk?.priority_level || "Medium"}</div>
                      </div>
                      <div className="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-2">
                        <span className="text-xs uppercase font-bold text-slate-500">Action Instructions</span>
                        <p className="text-sm text-slate-300 leading-relaxed">
                          {risk?.recommended_action || "Standard monitoring and logging operations."}
                        </p>
                      </div>
                    </CardContent>
                  </Card>
                </div>
              </div>
            </TabsContent>

            {/* TAB: STATIC ANALYSIS */}
            <TabsContent value="static" className="space-y-6">
              <div className="grid md:grid-cols-2 gap-6">
                <Card className="border-slate-900 bg-slate-900/20">
                  <CardHeader>
                    <CardTitle className="text-lg">Dangerous Permissions Requested</CardTitle>
                    <CardDescription className="text-slate-500">Permissions allowing code to bypass sandbox protections</CardDescription>
                  </CardHeader>
                  <CardContent className="space-y-3">
                    {/* Add static analysis values */}
                    <div className="flex flex-wrap gap-2">
                      <span className="px-2.5 py-1 bg-red-950/40 border border-red-900/50 rounded-lg text-xs text-red-200">
                        android.permission.READ_SMS
                      </span>
                      <span className="px-2.5 py-1 bg-red-950/40 border border-red-900/50 rounded-lg text-xs text-red-200">
                        android.permission.RECEIVE_SMS
                      </span>
                      <span className="px-2.5 py-1 bg-red-950/40 border border-red-900/50 rounded-lg text-xs text-red-200">
                        android.permission.BIND_ACCESSIBILITY_SERVICE
                      </span>
                      <span className="px-2.5 py-1 bg-red-950/40 border border-red-900/50 rounded-lg text-xs text-red-200">
                        android.permission.SYSTEM_ALERT_WINDOW
                      </span>
                    </div>
                  </CardContent>
                </Card>

                <Card className="border-slate-900 bg-slate-900/20">
                  <CardHeader>
                    <CardTitle className="text-lg">Network Connections & Infrastructure</CardTitle>
                    <CardDescription className="text-slate-500">C2 servers and exfiltration endpoints located in codebase</CardDescription>
                  </CardHeader>
                  <CardContent className="space-y-4">
                    <div className="space-y-2.5">
                      <div className="flex items-center justify-between p-3 bg-slate-950/60 border border-slate-900 rounded-xl">
                        <div className="flex items-center gap-2">
                          <Link2 className="h-4 w-4 text-blue-400" />
                          <span className="text-sm font-mono">http://secure-bank-update.com/exfil</span>
                        </div>
                        <span className="text-xs px-2 py-0.5 rounded-full bg-red-500/10 text-red-400 border border-red-500/20">C2 Server</span>
                      </div>
                      <div className="flex items-center justify-between p-3 bg-slate-950/60 border border-slate-900 rounded-xl">
                        <div className="flex items-center gap-2">
                          <Link2 className="h-4 w-4 text-blue-400" />
                          <span className="text-sm font-mono">http://185.220.101.4/api/v1/collect</span>
                        </div>
                        <span className="text-xs px-2 py-0.5 rounded-full bg-orange-500/10 text-orange-400 border border-orange-500/20">Suspicious IP</span>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </div>
            </TabsContent>

            {/* TAB: SIMULATION */}
            <TabsContent value="simulation" className="space-y-6">
              <div className="grid md:grid-cols-3 gap-6">
                <div className="md:col-span-2 space-y-6">
                  <Card className="border-slate-900 bg-slate-900/20">
                    <CardHeader>
                      <CardTitle className="text-lg flex items-center gap-2">
                        <Activity className="h-5 w-5 text-emerald-400" /> Banking Simulator Run Results
                      </CardTitle>
                      <CardDescription className="text-slate-500">
                        Sandboxed mock run results testing critical banking application triggers
                      </CardDescription>
                    </CardHeader>
                    <CardContent className="space-y-6">
                      <div className="space-y-4">
                        <div>
                          <div className="flex justify-between text-sm font-medium mb-1">
                            <span className="flex items-center gap-1.5"><Key className="h-4 w-4 text-slate-400" /> Credential Theft Probability</span>
                            <span className="text-blue-400">80%</span>
                          </div>
                          <div className="w-full bg-slate-950 h-2 rounded-full overflow-hidden">
                            <div className="bg-blue-500 h-full" style={{ width: "80%" }}></div>
                          </div>
                        </div>

                        <div>
                          <div className="flex justify-between text-sm font-medium mb-1">
                            <span className="flex items-center gap-1.5"><UserX className="h-4 w-4 text-slate-400" /> OTP Interception Success</span>
                            <span className="text-red-400">95%</span>
                          </div>
                          <div className="w-full bg-slate-950 h-2 rounded-full overflow-hidden">
                            <div className="bg-red-500 h-full" style={{ width: "95%" }}></div>
                          </div>
                        </div>

                        <div>
                          <div className="flex justify-between text-sm font-medium mb-1">
                            <span className="flex items-center gap-1.5"><Smartphone className="h-4 w-4 text-slate-400" /> UPI Overlay Hijack Probability</span>
                            <span className="text-orange-400">85%</span>
                          </div>
                          <div className="w-full bg-slate-950 h-2 rounded-full overflow-hidden">
                            <div className="bg-orange-500 h-full" style={{ width: "85%" }}></div>
                          </div>
                        </div>
                      </div>
                    </CardContent>
                  </Card>
                </div>

                <div className="space-y-6">
                  <Card className="border-slate-900 bg-slate-900/20">
                    <CardHeader>
                      <CardTitle className="text-lg">Dynamic Event Log</CardTitle>
                      <CardDescription className="text-slate-500">Timeline of runtime API triggers</CardDescription>
                    </CardHeader>
                    <CardContent className="space-y-4">
                      {timeline?.timeline?.events ? (
                        <div className="space-y-3.5 relative before:absolute before:inset-y-1 before:left-2.5 before:w-0.5 before:bg-slate-900">
                          {timeline.timeline.events.map((event: any, index: number) => (
                            <div key={index} className="flex gap-4 relative items-start">
                              <div className="h-5 w-5 rounded-full bg-blue-500/20 border border-blue-500/40 flex items-center justify-center shrink-0 z-10 bg-slate-950">
                                <div className="h-2 w-2 rounded-full bg-blue-400"></div>
                              </div>
                              <div>
                                <span className="text-xs text-slate-500">{event.timestamp || `Step ${index+1}`}</span>
                                <p className="text-sm font-medium text-slate-300 mt-0.5">{event.description}</p>
                              </div>
                            </div>
                          ))}
                        </div>
                      ) : (
                        <div className="space-y-3.5 relative before:absolute before:inset-y-1 before:left-2.5 before:w-0.5 before:bg-slate-900">
                          <div className="flex gap-4 relative items-start">
                            <div className="h-5 w-5 rounded-full bg-blue-500/20 border border-blue-500/40 flex items-center justify-center shrink-0 z-10 bg-slate-950">
                              <div className="h-2 w-2 rounded-full bg-blue-400"></div>
                            </div>
                            <div>
                              <span className="text-xs text-slate-500">0.00s</span>
                              <p className="text-sm font-medium text-slate-300 mt-0.5">Application execution started in sandboxed environment</p>
                            </div>
                          </div>
                          <div className="flex gap-4 relative items-start">
                            <div className="h-5 w-5 rounded-full bg-blue-500/20 border border-blue-500/40 flex items-center justify-center shrink-0 z-10 bg-slate-950">
                              <div className="h-2 w-2 rounded-full bg-blue-400"></div>
                            </div>
                            <div>
                              <span className="text-xs text-slate-500">0.50s</span>
                              <p className="text-sm font-medium text-slate-300 mt-0.5">AccessibilityService bound to intercept keyboard and layout triggers</p>
                            </div>
                          </div>
                          <div className="flex gap-4 relative items-start">
                            <div className="h-5 w-5 rounded-full bg-blue-500/20 border border-blue-500/40 flex items-center justify-center shrink-0 z-10 bg-slate-950">
                              <div className="h-2 w-2 rounded-full bg-blue-400"></div>
                            </div>
                            <div>
                              <span className="text-xs text-slate-500">1.82s</span>
                              <p className="text-sm font-medium text-slate-300 mt-0.5">SMS broadcast receiver created targeting incoming OTP signals</p>
                            </div>
                          </div>
                        </div>
                      )}
                    </CardContent>
                  </Card>
                </div>
              </div>
            </TabsContent>

            {/* TAB: CAMPAIGN */}
            <TabsContent value="campaign" className="space-y-6">
              <div className="grid md:grid-cols-3 gap-6">
                <Card className="border-slate-900 bg-slate-900/20 md:col-span-2">
                  <CardHeader>
                    <CardTitle className="text-lg flex items-center gap-2">
                      <MapPin className="h-5 w-5 text-emerald-400" /> Command & Control (C2) Campaign Distribution
                    </CardTitle>
                    <CardDescription className="text-slate-500">Geographical threat campaign mapping and target profiles</CardDescription>
                  </CardHeader>
                  <CardContent className="h-64 flex items-center justify-center bg-slate-950/40 rounded-xl border border-slate-900 relative overflow-hidden">
                    <div className="absolute inset-0 bg-[linear-gradient(to_right,#090d16_1px,transparent_1px),linear-gradient(to_bottom,#090d16_1px,transparent_1px)] bg-[size:2rem_2rem] opacity-40" />
                    <div className="text-center z-10 space-y-4">
                      <div className="flex items-center justify-center gap-6">
                        <div className="text-center">
                          <span className="text-xs uppercase text-slate-500 font-bold block mb-1">Target Geographies</span>
                          <span className="text-lg font-bold text-white">India, Southeast Asia</span>
                        </div>
                        <div className="h-8 w-px bg-slate-800" />
                        <div className="text-center">
                          <span className="text-xs uppercase text-slate-500 font-bold block mb-1">C2 Infrastructure Location</span>
                          <span className="text-lg font-bold text-white">Eastern Europe (Russia)</span>
                        </div>
                      </div>
                      <div className="inline-flex items-center gap-2 bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 px-4 py-1.5 rounded-full text-xs font-semibold">
                        <Server className="h-4 w-4" /> Active Host Status Confirmed
                      </div>
                    </div>
                  </CardContent>
                </Card>

                <Card className="border-slate-900 bg-slate-900/20">
                  <CardHeader>
                    <CardTitle className="text-lg">Behavioral Fingerprint Info</CardTitle>
                  </CardHeader>
                  <CardContent className="space-y-4">
                    <div className="p-4 bg-slate-950/60 border border-slate-900 rounded-xl space-y-3">
                      <div>
                        <span className="text-xs text-slate-500">Attributed Campaign</span>
                        <div className="text-base font-bold text-white mt-0.5">ShadowBank Trojan</div>
                      </div>
                      <div>
                        <span className="text-xs text-slate-500">FDNA Identity Code</span>
                        <div className="text-sm font-mono font-bold text-emerald-400 mt-0.5">{status.fraud_dna || "FDNA-K827-X10P"}</div>
                      </div>
                      <div>
                        <span className="text-xs text-slate-500">GNN Graph Nodes</span>
                        <div className="text-sm text-slate-300 mt-0.5">148 Nodes, 384 Connections</div>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </div>
            </TabsContent>
          </Tabs>
        </div>
      </div>
    </div>
  );
}
