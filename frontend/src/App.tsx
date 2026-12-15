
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
} from "lucide-react";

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

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [registration, setRegistration] = useState("");
  const [vehicle, setVehicle] = useState<Vehicle | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function searchVehicle(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();

    const reg = registration.trim().toUpperCase();

    if (!reg) {
      setError("Please enter a vehicle registration.");
      return;
    }

    setLoading(true);
    setError("");
    setVehicle(null);

    const endpoints = [
      "make",
      "colour",
      "fuel",
      "year",
      "engine_capacity",
      "tax_status",
      "euro_status",
      "emission"
    ];

    try {
      const responses = await Promise.all(
        endpoints.map((endpoint) =>
          fetch(`${API_URL}/vehicle/${endpoint}`, {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify({ registration: reg }),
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

      setVehicle({
        registration: reg,
        make: results[0].make,
        colour: results[1].colour,
        fuel: results[2].fuel,
        year: results[3].year,
        engine_capacity: results[4].engine_capacity,
        tax_status: results[5].tax_status,
        euro_status: results[6].euro_status,
        co2_emissions: results[7]["CO2 emission"],
      });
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

  const details = vehicle
    ? [
        { label: "Make", value: vehicle.make, icon: CarFront },
        { label: "Colour", value: vehicle.colour, icon: Palette },
        { label: "Fuel type", value: vehicle.fuel, icon: Fuel },
        { label: "Year", value: vehicle.year, icon: CalendarDays },
        {
          label: "Engine capacity",
          value: vehicle.engine_capacity
            ? `${vehicle.engine_capacity} cc`
            : undefined,
          icon: Gauge,
        },
        {
          label: "CO₂ emissions",
          value: vehicle.co2_emissions
            ? `${vehicle.co2_emissions} g/km`
            : undefined,
          icon: Gauge,
        },
      ]
    : [];

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <nav className="border-b border-white/10">
        <div className="mx-auto flex max-w-6xl items-center gap-3 px-6 py-5">
          <div className="rounded-xl bg-blue-600 p-2">
            <CarFront className="h-6 w-6" />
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
          <span className="block text-blue-400">
            vehicle, in one place.
          </span>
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

        {error && (
          <p className="mt-5 text-sm text-red-400">{error}</p>
        )}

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

                        <p className="text-sm text-slate-400">
                          {item.label}
                        </p>

                        <p className="mt-1 font-semibold">
                          {item.value || "Not available"}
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

                    <Badge
                      variant="outline"
                      className="border-white/30 text-white"
                    >
                      Not available
                    </Badge>
                  </div>

                  <div className="rounded-xl border border-white/10 p-5">
                    <div className="mb-3 flex items-center gap-2">
                      <CalendarDays className="text-blue-400" />
                      <span className="font-semibold">Tax status</span>
                    </div>

                    <Badge
                      variant="outline"
                      className="border-white/30 text-white"
                    >
                      {vehicle.tax_status || "Not available"}
                    </Badge>
                  </div>

                  <div className="rounded-xl border border-white/10 p-5">
                    <div className="mb-3 flex items-center gap-2">
                      <Leaf className="text-blue-400" />
                      <span className="font-semibold">Euro status</span>
                    </div>

                    <Badge
                      variant="outline"
                      className="border-white/30 text-white"
                    >
                      {vehicle.euro_status || "Not available"}
                    </Badge>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        )}
      </section>

      <footer className="border-t border-white/10 py-8 text-center text-sm text-slate-500">
        CarLookUP · Vehicle information lookup
        DVLA · For the  VSE API.
      </footer>
    </main>
  );
}

export default App;
