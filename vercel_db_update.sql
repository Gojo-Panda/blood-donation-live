-- Run this exact block of code in your Vercel Neon SQL Editor to upgrade your live database for the new features!

ALTER TABLE users 
ADD COLUMN IF NOT EXISTS age INTEGER,
ADD COLUMN IF NOT EXISTS phone TEXT,
ADD COLUMN IF NOT EXISTS address TEXT,
ADD COLUMN IF NOT EXISTS preferred_slot TEXT,
ADD COLUMN IF NOT EXISTS first_time_donor BOOLEAN DEFAULT FALSE,
ADD COLUMN IF NOT EXISTS recent_medication BOOLEAN DEFAULT FALSE,
ADD COLUMN IF NOT EXISTS recent_tattoos BOOLEAN DEFAULT FALSE,
ADD COLUMN IF NOT EXISTS legal_consent BOOLEAN DEFAULT FALSE;
