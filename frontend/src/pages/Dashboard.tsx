import { useEffect, useState } from 'react';
import KPI from '../components/KPI';
import { apiGet, apiPost } from '../api/client';

type KPIState = {
  reach: number;
  reply_rate: number;
  enrollment_rate: number;
  event_counts: Record<string, number>;
};

export default function Dashboard() {
  const [kpis, setKpis] = useState<KPIState | null>(null);
  const [error, setError] = useState<string>('');

  async function refresh() {
    try {
      const data = await apiGet('/analytics/kpis');
      setKpis(data);
      setError('');
    } catch (e: any) {
      setError(e.message);
    }
  }

  async function seedDemo() {
    try {
      await apiPost('/leads', {
        id: 'L1001',
        first_name: 'Asha',
        age_band: '18-21',
        district_code: 'D001',
        preferred_language: 'hi',
        digital_literacy_level: 'medium',
        consent_sms: true,
        consent_whatsapp: true,
      });
      await apiPost('/leads/L1001/score', {});
      await apiPost('/campaigns', {
        id: 'C1001',
        name: 'Demo Campaign',
        goal: 'onboarding_start',
        segment_filter: { district_code: ['D001'] }
      });
      await apiPost('/campaigns/C1001/approve', { approved_by: 'admin_1' });
      await apiPost('/messages/send', {
        campaign_id: 'C1001',
        lead_id: 'L1001',
        channel: 'whatsapp',
        template_key: 'whatsapp_short',
        values: {
          name: 'Asha',
          district: 'D001',
          program: 'SkillTrack',
          cta_link: 'https://example.org/apply'
        }
      });
      await refresh();
    } catch (e: any) {
      setError(e.message);
    }
  }

  useEffect(() => {
    refresh();
  }, []);

  return (
    <div className="container">
      <h1>Automated Outreach & Enrollment Dashboard</h1>
      <div style={{ display: 'flex', gap: 8, marginBottom: 12 }}>
        <button onClick={refresh}>Refresh</button>
        <button onClick={seedDemo}>Run Demo Flow</button>
      </div>
      {error && <div className="card" style={{ borderColor: '#e54' }}>{error}</div>}
      <div className="grid" style={{ marginTop: 12 }}>
        <KPI label="Reach" value={kpis?.reach ?? 0} />
        <KPI label="Reply Rate" value={kpis ? `${(kpis.reply_rate * 100).toFixed(1)}%` : '0%'} />
        <KPI label="Enrollment Rate" value={kpis ? `${(kpis.enrollment_rate * 100).toFixed(1)}%` : '0%'} />
      </div>
      <div className="card" style={{ marginTop: 12 }}>
        <h3>Event Counts</h3>
        <pre>{JSON.stringify(kpis?.event_counts ?? {}, null, 2)}</pre>
      </div>
    </div>
  );
}
