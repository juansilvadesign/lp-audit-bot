"use client";

import React, { ReactNode } from "react";
import { QueryClient, QueryClientProvider as QCP } from "@tanstack/react-query";

const queryClient = new QueryClient();

export default function QueryClientProvider({
  children,
}: {
  children: ReactNode;
}) {
  return <QCP client={queryClient}>{children}</QCP>;
}
