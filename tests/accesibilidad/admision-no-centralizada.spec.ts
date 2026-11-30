import { readFileSync } from 'node:fs';
import { expect, test } from '@playwright/test';

import type { Carrera } from '../../lib/datos/carreras';
import { rutaDeCarrera } from '../../lib/datos/ruta';

// La CI publica esta misma muestra con OFERTA_LOCAL=1; no depende de Supabase.
const muestra = JSON.parse(readFileSync('datos/ejemplos/carreras.json', 'utf8')) as { carreras: Carrera[] };
const fuera = muestra.carreras.find(carrera => carrera.codigo_sies === 'I111S4C39J1V1')!;
const dentro = muestra.carreras.find(carrera => carrera.codigo_sies === 'I70S1C41J1V1')!;
const explicacion = 'Esta carrera no entra por el sistema de admisión centralizado';

test.use({ viewport: { width: 360, height: 900 }, reducedMotion: 'reduce' });

for (const tema of ['light', 'dark'] as const) {
  test(`la ficha sin admisión centralizada explica las tres ausencias en tema ${tema}`, async ({ page }) => {
    expect(fuera.admision_centralizada).toBe(false);
    await page.emulateMedia({ colorScheme: tema });
    await page.goto(rutaDeCarrera(fuera));
    await expect(page.getByRole('heading', { level: 1 })).toContainText(/diseño gráfico/i);

    for (const titulo of ['Ponderaciones para postular', 'Vacantes', 'Puntaje de corte del año anterior']) {
      const tarjeta = page.getByRole('article').filter({
        has: page.getByRole('heading', { name: titulo, exact: true }),
      });
      await expect(tarjeta).toHaveCount(1);
      await expect(tarjeta.getByText('Sin datos suficientes', { exact: true })).toBeVisible();
      await expect(tarjeta.getByText(explicacion, { exact: false })).toContainText('se ingresa directamente en la institución');
      // Una ausencia explicada nunca puede presentarse como una cifra cero.
      await expect(tarjeta.locator('[data-cifra]')).toHaveCount(0);
    }

    await page.locator('html').evaluate(elemento => { elemento.style.fontSize = '200%'; });
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    await expect(page.getByRole('main').getByText(explicacion, { exact: false })).toHaveCount(3);
  });
}

test('una carrera centralizada conserva sus ponderaciones y no muestra el aviso de ingreso directo', async ({ page }) => {
  expect(dentro.admision_centralizada).toBe(true);
  await page.goto(rutaDeCarrera(dentro));
  const ponderaciones = page.getByRole('article').filter({
    has: page.getByRole('heading', { name: 'Ponderaciones para postular', exact: true }),
  });
  await expect(ponderaciones.locator('dl')).toBeVisible();
  await expect(ponderaciones.getByText('Sin datos suficientes', { exact: true })).toHaveCount(0);
  await expect(page.getByRole('main').getByText(explicacion, { exact: false })).toHaveCount(0);
});
