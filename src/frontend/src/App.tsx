import { useState } from 'react';
import { SegmentedControl } from './components/SegmentedControl';

export default function App() {
  const [locale, setLocale] = useState('zh-TW');
  const [theme, setTheme] = useState('light');

  return (
    <main style={{ padding: 32, display: 'flex', flexDirection: 'column', gap: 24 }}>
      <h1 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>SegmentedControl preview</h1>
      <section style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
        <h2 style={{ fontSize: 13, fontWeight: 600, margin: 0 }}>Language</h2>
        <SegmentedControl
          aria-label="Language selection"
          value={locale}
          onChange={setLocale}
          options={[
            { label: '繁體中文', value: 'zh-TW' },
            { label: '简体中文', value: 'zh-CN' },
            { label: 'English', value: 'en' },
            { label: '日本語', value: 'ja' },
            { label: '한국어', value: 'ko' },
          ]}
        />
      </section>
      <section style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
        <h2 style={{ fontSize: 13, fontWeight: 600, margin: 0 }}>Appearance</h2>
        <SegmentedControl
          aria-label="Appearance selection"
          value={theme}
          onChange={(next) => {
            setTheme(next);
            document.documentElement.setAttribute(
              'data-theme',
              next === 'dark' ? 'dark' : 'light',
            );
          }}
          options={[
            {
              label: 'Light',
              value: 'light',
              slot: (
                <span
                  style={{
                    display: 'block',
                    background: '#fff',
                    border: '1px solid #d8d0c4',
                  }}
                />
              ),
            },
            {
              label: 'Dark',
              value: 'dark',
              slot: (
                <span
                  style={{
                    display: 'block',
                    background: '#2b2823',
                    border: '1px solid #4a443c',
                  }}
                />
              ),
            },
            {
              label: 'System',
              value: 'system',
              slot: (
                <span
                  style={{
                    display: 'block',
                    background: 'linear-gradient(105deg, #fff 50%, #2b2823 50%)',
                    border: '1px solid #d8d0c4',
                  }}
                />
              ),
            },
          ]}
        />
      </section>
    </main>
  );
}
