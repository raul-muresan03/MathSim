"use client";

import { useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Menu, X, LogIn, BarChart3 } from "lucide-react";
import { getStoredUser, clearAuth } from "@/lib/auth";
import { useHydrated } from "@/hooks/useHydrated";

export default function Navbar() {
  const [isOpen, setIsOpen] = useState(false);
  const mounted = useHydrated();
  const currentUser = mounted ? getStoredUser() : null;
  const pathname = usePathname();

  const handleLogout = () => {
    clearAuth();
    window.location.assign(window.location.origin);
  };

  return (
    <nav className="bg-white dark:bg-slate-900 border-b border-gray-100 dark:border-slate-800 sticky top-0 z-50 shadow-sm transition-colors duration-300">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex">
            <Link href="/" className="flex-shrink-0 flex items-center gap-2">
              <span className="font-bold text-xl text-blue-600 dark:text-blue-400">MathSim</span>
            </Link>
          </div>
          <div className="hidden sm:flex sm:items-center sm:gap-3">
            {currentUser ? (
              <div className="flex items-center gap-3">
                {pathname === "/" && (
                  <Link
                    href="/student"
                    className="inline-flex items-center gap-2 px-5 py-2 text-sm font-semibold rounded-full text-white bg-[#0066ff] hover:bg-blue-700 transition-colors shadow-sm"
                  >
                    Generează Simularea
                  </Link>
                )}
                <Link
                  href="/student/stats"
                  className="inline-flex items-center gap-1.5 px-4 py-2 text-sm font-bold rounded-full text-[#0066ff] dark:text-blue-400 bg-blue-50 dark:bg-blue-950/50 hover:bg-blue-100 dark:hover:bg-blue-900/50 transition-colors"
                >
                  <BarChart3 className="w-4 h-4" />
                  Statisticile Mele
                </Link>
                <span className="font-bold text-slate-900 dark:text-slate-100 text-sm px-2 select-none">
                  {currentUser.username}
                </span>
                <button
                  onClick={handleLogout}
                  className="inline-flex items-center gap-1.5 px-4 py-2 text-sm font-bold text-red-600 dark:text-red-400 bg-red-50 dark:bg-red-950/50 hover:bg-red-100 dark:hover:bg-red-900/50 rounded-full transition-colors cursor-pointer"
                >
                  <LogIn className="w-4 h-4 rotate-180" />
                  Deconectare
                </button>
              </div>
            ) : (
              <div className="flex items-center gap-3">
                <Link
                  href="/login"
                  className="inline-flex items-center gap-2 px-5 py-2 text-sm font-bold rounded-full text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
                >
                  Autentificare
                </Link>
                <Link
                  href="/register"
                  className="inline-flex items-center gap-2 px-6 py-2 text-sm font-bold rounded-full text-white bg-blue-600 hover:bg-blue-700 transition-colors shadow-sm"
                >
                  Înregistrare
                </Link>
              </div>
            )}
          </div>
          <div className="-mr-2 flex items-center sm:hidden">
            <button
              onClick={() => setIsOpen(!isOpen)}
              type="button"
              className="inline-flex items-center justify-center p-2 rounded-md text-gray-400 hover:text-gray-500 hover:bg-gray-100 dark:hover:bg-slate-800 focus:outline-none focus:ring-2 focus:ring-inset focus:ring-blue-500"
            >
              <span className="sr-only">Deschide meniul principal</span>
              {isOpen ? (
                <X className="block h-6 w-6" aria-hidden="true" />
              ) : (
                <Menu className="block h-6 w-6" aria-hidden="true" />
              )}
            </button>
          </div>
        </div>
      </div>
      {isOpen && (
        <div className="sm:hidden border-t border-gray-100 dark:border-slate-800 px-4 py-3 space-y-2">
          {currentUser ? (
            <>
              <div className="text-xs font-bold text-slate-400 uppercase px-2">
                {currentUser.username}
              </div>
              {pathname === "/" && (
                <Link
                  href="/student"
                  onClick={() => setIsOpen(false)}
                  className="block px-3 py-2 rounded-xl text-sm font-bold text-white bg-[#0066ff]"
                >
                  Generează Simularea
                </Link>
              )}
              <Link
                href="/student/stats"
                onClick={() => setIsOpen(false)}
                className="flex items-center gap-2 px-3 py-2 rounded-xl text-sm font-bold text-[#0066ff] dark:text-blue-400 hover:bg-blue-50 dark:hover:bg-blue-950/50"
              >
                <BarChart3 className="w-4 h-4" />
                Statisticile Mele
              </Link>
              <button
                onClick={handleLogout}
                className="w-full flex items-center gap-2 px-3 py-2 rounded-xl text-sm font-bold text-red-600 dark:text-red-400 hover:bg-red-50 dark:hover:bg-red-950/50"
              >
                <LogIn className="w-4 h-4 rotate-180" />
                Deconectare
              </button>
            </>
          ) : (
            <>
              <Link
                href="/login"
                onClick={() => setIsOpen(false)}
                className="flex items-center gap-2 px-3 py-2 rounded-xl text-sm font-bold text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800"
              >
                <LogIn className="w-4 h-4" />
                Autentificare
              </Link>
              <Link
                href="/register"
                onClick={() => setIsOpen(false)}
                className="block px-3 py-2 rounded-xl text-sm font-bold text-white bg-blue-600 text-center"
              >
                Înregistrare
              </Link>
            </>
          )}
        </div>
      )}
    </nav>
  );
}
