'use client'

import React, { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import { useAuthStore } from '@/stores/authStore'

const ALLOWED_TEAM_ROLES = new Set([
  'team',
  'team_manager',
  'team_coordinator',
  'team_technician',
  'manager',
  'coordinator',
  'technician',
  'project_team',
  'admin',
])

export default function TeamLayout({ children }: { children: React.ReactNode }) {
  const router = useRouter()
  const { isLoggedIn, user } = useAuthStore()
  const [hydrated, setHydrated] = useState(false)

  useEffect(() => {
    setHydrated(true)
  }, [])

  useEffect(() => {
    if (!hydrated) return
    const roles = (user?.role || '').split(',').map((r) => r.trim().toLowerCase())
    const allowed = roles.some((r) => ALLOWED_TEAM_ROLES.has(r))
    if (!isLoggedIn || !allowed) {
      router.replace('/login')
    }
  }, [hydrated, isLoggedIn, user, router])

  if (!hydrated || !isLoggedIn) return null
  const roles = (user?.role || '').split(',').map((r) => r.trim().toLowerCase())
  if (!roles.some((r) => ALLOWED_TEAM_ROLES.has(r))) return null

  return <>{children}</>
}
