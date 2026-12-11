-- ═══════════════════════════════════════════════════════════════════════════
-- AGEING INVENTORY BY PLANT — Plant | Section | Size | Thickness | Current MT | > 60 d MT
-- Rule S10 (docs/inventory-dashboard-rules.md): per plant and size key, invoices drain the
-- OLDEST production first (by weight = tubes × skus.weight_per_tube, rule S2; as skuAgeing in src/lib/calc.js); what survives is
-- "current inventory", aged as_of − date_of_production; > 60 days means 61 or more.
-- A size invoiced beyond its production at a plant has no surviving stock → not listed.
-- ═══════════════════════════════════════════════════════════════════════════
with params as (select date '2026-12-11' as as_of),          -- ← as-of date
sku_dim as (
  select distinct on (sku_code) sku_code, product_type as section,
         coalesce(nullif(nominal_bore,''), height||'x'||breadth) as size_part,
         thickness::numeric as thk, weight_per_tube::numeric as wpt
  from skus order by sku_code, created_at desc
),
prod as (
  select p.plant, sd.section, sd.size_part, sd.thk, p.date_of_production as dt, p.id,
         p.tube_count * sd.wpt / 1000 as mt   -- S2 / CLAUDE.md: master weightPerTube, never the stored total_weight
  from productions p join sku_dim sd on sd.sku_code = p.sku_code
  where not p.deleted
),
disp as (
  select e->>'plant' as plant, sd.section, sd.size_part, sd.thk, sum((e->>'weight')::numeric) as dmt
  from dispatches d cross join lateral jsonb_array_elements(d.bundle_entries) e
  join sku_dim sd on sd.sku_code = e->>'skuCode'
  where not d.deleted
  group by 1, 2, 3, 4
),
layers as (
  select p.*, coalesce(d.dmt, 0) as dmt,
         sum(p.mt) over (partition by p.plant, p.section, p.size_part, p.thk
                         order by p.dt, p.id rows unbounded preceding) as cum
  from prod p left join disp d using (plant, section, size_part, thk)
),
surv as (
  select l.plant, l.section, l.size_part, l.thk,
         greatest(0, least(l.mt, l.cum - l.dmt)) as smt, (pp.as_of - l.dt) as age
  from layers l cross join params pp
)
select initcap(plant) as plant, section,
       case when section = 'CHS' then size_part || ' NB' else size_part end as size,
       thk,
       sum(smt)                                       as current_mt,
       coalesce(sum(smt) filter (where age > 60), 0)  as ageing_gt60_mt
from surv
group by plant, section, size_part, thk
having sum(smt) > 1e-9
order by plant, section, size_part, thk;
