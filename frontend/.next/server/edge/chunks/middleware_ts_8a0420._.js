(globalThis.TURBOPACK = globalThis.TURBOPACK || []).push(["chunks/middleware_ts_8a0420._.js", {

"[project]/middleware.ts [middleware] (ecmascript)": (({ r: __turbopack_require__, f: __turbopack_require_context__, i: __turbopack_import__, s: __turbopack_esm__, v: __turbopack_export_value__, n: __turbopack_export_namespace__, c: __turbopack_cache__, l: __turbopack_load__, j: __turbopack_dynamic__, g: global, __dirname, k: __turbopack_refresh__ }) => (() => {
"use strict";

// middleware.ts
__turbopack_esm__({
    "config": ()=>config,
    "middleware": ()=>middleware
});
var __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$esm$2f$server$2f$web$2f$exports$2f$next$2d$response$2e$js__$5b$middleware$5d$__$28$ecmascript$29$__ = __turbopack_import__("[project]/node_modules/next/dist/esm/server/web/exports/next-response.js [middleware] (ecmascript)");
"__TURBOPACK__ecmascript__hoisting__location__";
;
function middleware(request) {
    // Get the token from cookies or localStorage (we'll check for a header in API calls)
    const token = request.cookies.get('token')?.value || null;
    // Define protected routes
    const protectedPaths = [
        '/dashboard',
        '/',
        '/profile'
    ]; // Adjust these as needed
    const isProtectedPath = protectedPaths.some((path)=>request.nextUrl.pathname.startsWith(path));
    // If user is trying to access a protected route without a token
    if (isProtectedPath && !token) {
        // Redirect to login page
        return __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$esm$2f$server$2f$web$2f$exports$2f$next$2d$response$2e$js__$5b$middleware$5d$__$28$ecmascript$29$__["default"].redirect(new URL('/login', request.url));
    }
    // Allow the request to proceed
    return __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$esm$2f$server$2f$web$2f$exports$2f$next$2d$response$2e$js__$5b$middleware$5d$__$28$ecmascript$29$__["default"].next();
}
const config = {
    matcher: [
        /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */ '/((?!api|_next/static|_next/image|favicon.ico).*)'
    ]
};

})()),
}]);

//# sourceMappingURL=middleware_ts_8a0420._.js.map