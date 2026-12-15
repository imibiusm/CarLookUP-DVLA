import { useState } from "react";
import type { FormEvent } from "react";

import {
  Search,
  CarFront,
  ShieldCheck,
  CalendarDays,
  Fuel,
  Palette,
  Gauge,
  Loader2,
  Leaf,
  FileDown,
  GitCompareArrows,
} from "lucide-react";

import jsPDF from "jspdf";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import {
  Card,
  CardContent,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

type Vehicle = {
  registration?: string;
  make?: string;
  colour?: string;
  fuel?: string;
  year?: number;
  engine_capacity?: number;
  co2_emissions?: number;
  mot_status?: string;
  tax_status?: string;
  euro_status?: string;
};

const API_URL = import.meta.env.DEV
  ? "http://127.0.0.1:8000"
  : "https://carlookup-dvla.onrender.com";
const VEHICLE_ENDPOINTS = [
  "make",
  "colour",
  "fuel",
  "year",
  "engine_capacity",
  "tax_status",
  "euro_status",
  "emission",
];

async function fetchVehicleData(registration: string): Promise<Vehicle> {
  const responses = await Promise.all(
    VEHICLE_ENDPOINTS.map((endpoint) =>
      fetch(`${API_URL}/vehicle/${endpoint}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ registration }),
      })
    )
  );

  const results = await Promise.all(
    responses.map(async (response) => {
      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Unable to retrieve vehicle information."
        );
      }

      return data;
    })
  );

  return {
    registration,
    make: results[0].make,
    colour: results[1].colour,
    fuel: results[2].fuel,
    year: results[3].year,
    engine_capacity: results[4].engine_capacity,
    tax_status: results[5].tax_status,
    euro_status: results[6].euro_status,
    co2_emissions: results[7]["CO2 emission"],
  };
}

function App() {
  const [registration, setRegistration] = useState("");
  const [vehicle, setVehicle] = useState<Vehicle | null>(null);
  const [history, setHistory] = useState<string[]>(() => {
    try {
      const savedHistory = localStorage.getItem("vehicleHistory");
      const parsedHistory: unknown = savedHistory
        ? JSON.parse(savedHistory)
        : [];

      return Array.isArray(parsedHistory)
        ? parsedHistory.filter(
            (item): item is string => typeof item === "string"
          )
        : [];
    } catch {
      return [];
    }
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Vehicle comparison state
  const [compareRegistration1, setCompareRegistration1] = useState("");
  const [compareRegistration2, setCompareRegistration2] = useState("");
  const [comparison, setComparison] = useState<[Vehicle, Vehicle] | null>(null);
  const [comparing, setComparing] = useState(false);
  const [compareError, setCompareError] = useState("");

  const saveToHistory = (registrationToSave: string) => {
    setHistory((currentHistory) => {
      const updatedHistory = [
        registrationToSave,
        ...currentHistory.filter((item) => item !== registrationToSave),
      ].slice(0, 10);

      localStorage.setItem("vehicleHistory", JSON.stringify(updatedHistory));
      return updatedHistory;
    });
  };

  const removeFromHistory = (registrationToRemove: string) => {
    setHistory((currentHistory) => {
      const updatedHistory = currentHistory.filter(
        (item) => item !== registrationToRemove
      );

      localStorage.setItem("vehicleHistory", JSON.stringify(updatedHistory));
      return updatedHistory;
    });
  };

  const clearHistory = () => {
    setHistory([]);
    localStorage.removeItem("vehicleHistory");
  };

  function downloadPDF() {
    if (!vehicle) return;

    const doc = new jsPDF();

    // Header
    doc.setFillColor(15, 23, 42);
    doc.rect(0, 0, 210, 40, "F");

    doc.setTextColor(255, 255, 255);
    doc.setFontSize(22);
    doc.setFont("helvetica", "bold");
    doc.text("CarLookUP", 20, 20);

    doc.setFontSize(10);
    doc.setFont("helvetica", "normal");
    doc.text("VEHICLE INFORMATION REPORT", 20, 29);

    // Registration
    doc.setTextColor(30, 41, 59);
    doc.setFontSize(18);
    doc.setFont("helvetica", "bold");
    doc.text(vehicle.registration || registration.toUpperCase(), 20, 55);

    doc.setFontSize(11);
    doc.setFont("helvetica", "normal");
    doc.text("Vehicle specifications", 20, 68);

    // Vehicle details
    const pdfDetails: [string, string | number | undefined][] = [
      ["Make", vehicle.make],
      ["Colour", vehicle.colour],
      ["Fuel type", vehicle.fuel],
      ["Year", vehicle.year],
      [
        "Engine capacity",
        vehicle.engine_capacity !== undefined
          ? `${vehicle.engine_capacity} cc`
          : undefined,
      ],
      [
        "CO2 emissions",
        vehicle.co2_emissions !== undefined
          ? `${vehicle.co2_emissions} g/km`
          : undefined,
      ],
      ["Tax status", vehicle.tax_status],
      ["Euro status", vehicle.euro_status],
    ];

    let y = 85;

    pdfDetails.forEach(([label, value]) => {
      if (value === undefined || value === null || value === "") return;

      doc.setFont("helvetica", "bold");
      doc.setTextColor(71, 85, 105);
      doc.text(`${label}:`, 20, y);

      doc.setFont("helvetica", "normal");
      doc.setTextColor(15, 23, 42);
      doc.text(String(value), 75, y);

      y += 12;
    });

    // MOT status
    y += 8;

    doc.setFont("helvetica", "bold");
    doc.text("MOT status", 20, y);

    doc.setFont("helvetica", "normal");
    doc.text(vehicle.mot_status || "Not available", 75, y);

    // Footer
    doc.setFontSize(9);
    doc.setTextColor(120, 120, 120);
    doc.text(
      "Generated by CarLookUP. Information is subject to source availability.",
      20,
      280
    );

    // Download
    doc.save(`CarLookUP-${vehicle.registration || "Vehicle"}.pdf`);
  }

  async function searchVehicle(
    e?: FormEvent<HTMLFormElement>,
    registrationToSearch?: string
  ) {
    e?.preventDefault();

    const reg = (registrationToSearch ?? registration).trim().toUpperCase();

    if (!reg) {
      setError("Please enter a vehicle registration.");
      return;
    }

    setLoading(true);
    setError("");
    setVehicle(null);

    try {
      const vehicleData = await fetchVehicleData(reg);
      setVehicle(vehicleData);
      saveToHistory(reg);
      setRegistration(reg);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong. Please try again."
      );
    } finally {
      setLoading(false);
    }
  }

  // Fetch both vehicles and prepare the comparison
  async function compareVehicles(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();

    const reg1 = compareRegistration1.trim().toUpperCase();
    const reg2 = compareRegistration2.trim().toUpperCase();

    if (!reg1 || !reg2) {
      setCompareError("Enter both vehicle registrations to compare.");
      return;
    }

    if (reg1 === reg2) {
      setCompareError("Enter two different vehicle registrations.");
      return;
    }

    setComparing(true);
    setCompareError("");
    setComparison(null);

    try {
      const [vehicle1, vehicle2] = await Promise.all([
        fetchVehicleData(reg1),
        fetchVehicleData(reg2),
      ]);

      setComparison([vehicle1, vehicle2]);
      saveToHistory(reg1);
      saveToHistory(reg2);
      setCompareRegistration1(reg1);
      setCompareRegistration2(reg2);
    } catch (err) {
      setCompareError(
        err instanceof Error
          ? err.message
          : "Unable to compare these vehicles. Please try again."
      );
    } finally {
      setComparing(false);
    }
  }

  const details = vehicle
    ? [
        { label: "Make", value: vehicle.make, icon: CarFront },
        { label: "Colour", value: vehicle.colour, icon: Palette },
        { label: "Fuel type", value: vehicle.fuel, icon: Fuel },
        { label: "Year", value: vehicle.year, icon: CalendarDays },
        {
          label: "Engine capacity",
          value:
            vehicle.engine_capacity !== undefined
              ? `${vehicle.engine_capacity} cc`
              : undefined,
          icon: Gauge,
        },
        {
          label: "CO₂ emissions",
          value:
            vehicle.co2_emissions !== undefined
              ? `${vehicle.co2_emissions} g/km`
              : undefined,
          icon: Gauge,
        },
      ]
    : [];

  const comparisonRows = [
    { label: "Make", getValue: (v: Vehicle) => v.make },
    { label: "Colour", getValue: (v: Vehicle) => v.colour },
    { label: "Fuel type", getValue: (v: Vehicle) => v.fuel },
    { label: "Year", getValue: (v: Vehicle) => v.year },
    {
      label: "Engine capacity",
      getValue: (v: Vehicle) =>
        v.engine_capacity !== undefined ? `${v.engine_capacity} cc` : undefined,
    },
    {
      label: "CO₂ emissions",
      getValue: (v: Vehicle) =>
        v.co2_emissions !== undefined ? `${v.co2_emissions} g/km` : undefined,
    },
    { label: "Tax status", getValue: (v: Vehicle) => v.tax_status },
    { label: "Euro status", getValue: (v: Vehicle) => v.euro_status },
    { label: "MOT status", getValue: (v: Vehicle) => v.mot_status },
  ];

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <nav className="border-b border-white/10">
        <div className="mx-auto flex max-w-6xl items-center gap-3 px-6 py-5">
          <div className="rounded-xl bg-blue-600 p-2">
            <img
              src="/logo.png"
              alt="CarLookUP logo"
              className="h-8 w-8 object-contain"
            />
          </div>

          <span className="text-xl font-bold tracking-tight">
            CarLook<span className="text-blue-400">UP</span>
          </span>
        </div>
      </nav>

      <section className="mx-auto max-w-4xl px-6 py-24 text-center">
        <Badge className="mb-6 border-blue-400/20 bg-blue-400/10 text-blue-300">
          Vehicle information lookup
        </Badge>

        <h1 className="text-4xl font-bold tracking-tight sm:text-6xl">
          Everything about your
          <span className="block text-blue-400">vehicle, in one place.</span>
        </h1>

        <p className="mx-auto mt-6 max-w-xl text-slate-400">
          Enter a UK vehicle registration to look up its available vehicle,
          MOT and tax information.
        </p>

        <form
          onSubmit={searchVehicle}
          className="mx-auto mt-10 flex max-w-xl flex-col gap-3 sm:flex-row"
        >
          <Input
            value={registration}
            onChange={(e) => setRegistration(e.target.value)}
            placeholder="Enter registration (e.g. AB12 CDE)"
            className="h-14 border-white/10 bg-slate-900 text-lg uppercase text-white placeholder:normal-case placeholder:text-slate-500"
          />

          <Button
            type="submit"
            disabled={loading}
            className="h-14 bg-blue-600 px-8 hover:bg-blue-700"
          >
            {loading ? (
              <Loader2 className="mr-2 h-5 w-5 animate-spin" />
            ) : (
              <Search className="mr-2 h-5 w-5" />
            )}
            {loading ? "Searching..." : "Search"}
          </Button>
        </form>

        {/* Vehicle comparison */}
        <Card className="mx-auto mt-8 max-w-3xl border-white/10 bg-slate-900 text-left text-white">
          <CardHeader>
            <CardTitle className="flex items-center gap-2 text-xl">
              <GitCompareArrows className="text-blue-400" />
              Compare two vehicles
            </CardTitle>
            <p className="text-sm text-slate-400">
              Enter two UK registrations to compare their specifications side by
              side.
            </p>
          </CardHeader>

          <CardContent>
            <form onSubmit={compareVehicles} className="grid gap-3 sm:grid-cols-2">
              <Input
                value={compareRegistration1}
                onChange={(e) => setCompareRegistration1(e.target.value)}
                placeholder="First registration"
                aria-label="First vehicle registration"
                className="h-12 border-white/10 bg-white text-black uppercase placeholder:normal-case placeholder:text-slate-500"
              />
              <Input
                value={compareRegistration2}
                onChange={(e) => setCompareRegistration2(e.target.value)}
                placeholder="Second registration"
                aria-label="Second vehicle registration"
                className="h-12 border-white/10 bg-white text-black uppercase placeholder:normal-case placeholder:text-slate-500"
              />
              <Button
                type="submit"
                disabled={comparing}
                className="h-12 bg-blue-600 hover:bg-blue-700 sm:col-span-2"
              >
                {comparing ? (
                  <Loader2 className="mr-2 h-5 w-5 animate-spin" />
                ) : (
                  <GitCompareArrows className="mr-2 h-5 w-5" />
                )}
                {comparing ? "Comparing vehicles..." : "Compare vehicles"}
              </Button>
            </form>

            {compareError && (
              <p className="mt-4 text-sm text-red-400">{compareError}</p>
            )}

            {comparison && (
              <div className="mt-6 overflow-hidden rounded-xl border border-white/10">
                <div className="grid grid-cols-3 bg-slate-950 p-3 text-center">
                  <p className="text-xs font-semibold uppercase tracking-wide text-slate-400">
                    Specification
                  </p>
                  <p className="break-words font-mono text-sm font-bold text-blue-300">
                    {comparison[0].registration}
                  </p>
                  <p className="break-words font-mono text-sm font-bold text-blue-300">
                    {comparison[1].registration}
                  </p>
                </div>

                {comparisonRows.map((row, index) => (
                  <div
                    key={row.label}
                    className={`grid grid-cols-3 items-center gap-2 p-3 text-center text-sm ${
                      index % 2 === 0 ? "bg-slate-800/70" : "bg-slate-900"
                    }`}
                  >
                    <span className="text-left font-medium text-slate-400">
                      {row.label}
                    </span>
                    <span className="break-words font-semibold">
                      {row.getValue(comparison[0]) ?? "Not available"}
                    </span>
                    <span className="break-words font-semibold">
                      {row.getValue(comparison[1]) ?? "Not available"}
                    </span>
                  </div>
                ))}
              </div>
            )}
          </CardContent>
        </Card>

        {/* Search history */}
        {history.length > 0 && (
          <Card className="mx-auto mt-8 max-w-xl border-white/10 bg-slate-900 text-left text-white">
            <CardHeader>
              <div className="flex items-center justify-between gap-3">
                <CardTitle className="text-lg">Recent Searches</CardTitle>
                <Button
                  type="button"
                  variant="ghost"
                  size="sm"
                  onClick={clearHistory}
                  className="text-slate-300 hover:bg-slate-800 hover:text-white"
                >
                  Clear history
                </Button>
              </div>
            </CardHeader>

            <CardContent className="space-y-3">
              {history.map((reg) => (
                <div
                  key={reg}
                  className="flex items-center justify-between gap-3 rounded-lg border border-white/10 bg-slate-950 p-3"
                >
                  <span className="font-mono font-semibold tracking-wider">
                    {reg}
                  </span>

                  <div className="flex items-center gap-2">
                    <Button
                      type="button"
                      variant="outline"
                      size="sm"
                      disabled={loading}
                      className="border-white/20 bg-white text-black hover:bg-slate-200"
                      onClick={() => {
                        setRegistration(reg);
                        void searchVehicle(undefined, reg);
                      }}
                    >
                      Search again
                    </Button>
                    <Button
                      type="button"
                      variant="ghost"
                      size="sm"
                      onClick={() => removeFromHistory(reg)}
                      className="text-slate-400 hover:bg-slate-800 hover:text-white"
                    >
                      Remove
                    </Button>
                  </div>
                </div>
              ))}
            </CardContent>
          </Card>
        )}

        {error && <p className="mt-5 text-sm text-red-400">{error}</p>}

        {vehicle && (
          <div className="mt-12 text-left">
            <Card className="border-white/10 bg-slate-900 text-white">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-xl">
                  <CarFront className="text-blue-400" />
                  Vehicle details
                </CardTitle>

                <p className="text-sm text-slate-400">
                  Registration: {vehicle.registration}
                </p>
              </CardHeader>

              <CardContent>
                <div className="grid gap-4 sm:grid-cols-2 md:grid-cols-3">
                  {details.map((item) => {
                    const Icon = item.icon;

                    return (
                      <div
                        key={item.label}
                        className="rounded-xl border border-white/10 bg-slate-950 p-4"
                      >
                        <Icon className="mb-3 h-5 w-5 text-blue-400" />

                        <p className="text-sm text-slate-400">{item.label}</p>

                        <p className="mt-1 font-semibold">
                          {item.value ?? "Not available"}
                        </p>
                      </div>
                    );
                  })}
                </div>

                <div className="mt-6 grid gap-4 sm:grid-cols-2 md:grid-cols-3">
                  <div className="rounded-xl border border-white/10 p-5">
                    <div className="mb-3 flex items-center gap-2">
                      <ShieldCheck className="text-blue-400" />
                      <span className="font-semibold">MOT status</span>
                    </div>

                    <Badge variant="outline" className="border-white/30 text-white">
                      {vehicle.mot_status || "Not available"}
                    </Badge>
                  </div>

                  <div className="rounded-xl border border-white/10 p-5">
                    <div className="mb-3 flex items-center gap-2">
                      <CalendarDays className="text-blue-400" />
                      <span className="font-semibold">Tax status</span>
                    </div>

                    <Badge variant="outline" className="border-white/30 text-white">
                      {vehicle.tax_status || "Not available"}
                    </Badge>
                  </div>

                  <div className="rounded-xl border border-white/10 p-5">
                    <div className="mb-3 flex items-center gap-2">
                      <Leaf className="text-blue-400" />
                      <span className="font-semibold">Euro status</span>
                    </div>

                    <Badge variant="outline" className="border-white/30 text-white">
                      {vehicle.euro_status || "Not available"}
                    </Badge>
                  </div>
                </div>

                <div className="mt-8 flex justify-center">
                  <Button
                    type="button"
                    onClick={downloadPDF}
                    className="h-12 bg-blue-600 px-8 hover:bg-blue-700"
                  >
                    <FileDown className="mr-2 h-5 w-5" />
                    Download PDF Report
                  </Button>
                </div>
              </CardContent>
            </Card>
          </div>
        )}
      </section>

      <footer className="border-t border-white/10 py-8 text-center text-sm text-slate-500">
        CarLookUP · Vehicle information lookup
        <br />
        DVLA · For the VSE API.
      </footer>
    </main>
  );
}

export default App;
