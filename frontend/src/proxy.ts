import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";

// UX-only redirects. JWT claims decoded here are not verified.
// The backend authenticates tokens and authorizes protected API requests.
// Do not treat these redirects as an authorization boundary.

const PUBLIC_ROUTES = ["/login", "/register", "/"];
const STUDENT_ROUTES = ["/student"];

function parseCookieToken(request: NextRequest): { username: string | null } {
  const token = request.cookies.get("auth_token")?.value;
  if (!token) return { username: null };
  try {
    const parts = token.split(".");
    if (parts.length !== 3) return { username: null };
    const payload = JSON.parse(atob(parts[1]));
    return { username: payload.sub || null };
  } catch {
    return { username: null };
  }
}

export default function proxy(request: NextRequest) {
  const { pathname } = request.nextUrl;
  const { username } = parseCookieToken(request);

  if (STUDENT_ROUTES.some((r) => pathname.startsWith(r))) {
    if (!username) {
      return NextResponse.redirect(new URL("/login", request.url));
    }
  }

  if (PUBLIC_ROUTES.some((r) => pathname === r)) {
    if (username) {
      return NextResponse.redirect(new URL("/student", request.url));
    }
  }

  return NextResponse.next();
}

export const config = {
  matcher: ["/student/:path*", "/login", "/register", "/"],
};
