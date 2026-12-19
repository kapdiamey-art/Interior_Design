'use client'

import React, { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import { useAuthStore } from '@/stores/authStore'

export default function EnterpriseLayout({ children }: { children: React.ReactNode }) {
  const router = useRouter()
  const { isLoggedIn, user } = useAuthStore()
  const [hydrated, setHydrated] = useState(false)

  useEffect(() => {
    setHydrated(true)
  }, [])

  useEffect(() => {
    if (!hydrated) return
    const roles = (user?.role || '').split(',').map((r) => r.trim().toLowerCase())
    const allowed = roles.includes('enterprise') || roles.includes('admin')
    if (!isLoggedIn || !allowed) {
      router.replace('/login')
    }
  }, [hydrated, isLoggedIn, user, router])

  if (!hydrated || !isLoggedIn) return null
  const roles = (user?.role || '').split(',').map((r) => r.trim().toLowerCase())
  if (!roles.includes('enterprise') && !roles.includes('admin')) return null

  return <>{children}</>
}
