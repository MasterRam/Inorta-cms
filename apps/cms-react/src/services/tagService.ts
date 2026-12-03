import { api } from '@/services/api'
import type { Tag } from '@/types/api'

export const tagService = {
  getAll: async (): Promise<Tag[]> => {
    const res = await api.get('/api/tags')
    return res.data
  },
  getById: async (id: number): Promise<Tag> => {
    const res = await api.get(`/api/tags/${id}`)
    return res.data
  },
  create: async (payload: { name: string }): Promise<Tag> => {
    const res = await api.post('/api/tags', payload)
    return res.data
  },
  update: async (id: number, payload: Partial<{ name: string }>): Promise<Tag> => {
    const res = await api.put(`/api/tags/${id}`, payload)
    return res.data
  },
  delete: async (id: number): Promise<void> => {
    await api.delete(`/api/tags/${id}`)
  },
}
