/**
 * Page du tableau de bord principal.
 * Affiche le solde de crédits et les fonctionnalités disponibles.
 */

import React from 'react';
import { useAuth } from '../contexts/AuthContext';
import CreditDisplay from '../components/CreditDisplay';
import '../styles/Dashboard.css';

const Dashboard: React.FC = () => {
  const { user, logout } = useAuth();

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <div className="header-content">
          <h1>Audit de Conformité E-invoicing</h1>
          <div className="header-actions">
            <span className="user-email">{user?.email}</span>
            <button onClick={logout} className="btn btn-secondary">
              Déconnexion
            </button>
          </div>
        </div>
      </header>

      <div className="dashboard-content">
        <aside className="dashboard-sidebar">
          <CreditDisplay />
          
          <nav className="dashboard-nav">
            <h3>Menu</h3>
            <ul>
              <li className="active">
                <a href="/dashboard">📊 Tableau de bord</a>
              </li>
              <li>
                <a href="/analyzer">🔍 Analyseur de factures</a>
              </li>
              <li>
                <a href="/generator">📄 Générateur Factur-X</a>
              </li>
              <li>
                <a href="/audit">✅ Diagnostic de conformité</a>
              </li>
            </ul>
          </nav>
        </aside>

        <main className="dashboard-main">
          <div className="welcome-section">
            <h2>Bienvenue sur votre espace de conformité</h2>
            <p>
              Votre compte est actif avec <strong>{user?.remaining_credits} crédits</strong> disponibles.
            </p>
          </div>

          <div className="features-grid">
            <div className="feature-card">
              <div className="feature-icon">🔍</div>
              <h3>Analyseur de Factures</h3>
              <p>
                Déposez une facture et notre IA vérifie instantanément sa conformité
                avec les nouvelles exigences de l'e-invoicing.
              </p>
              <button className="btn btn-primary">Analyser une facture</button>
              <span className="feature-cost">10 crédits</span>
            </div>

            <div className="feature-card">
              <div className="feature-icon">📄</div>
              <h3>Générateur Factur-X</h3>
              <p>
                Créez des factures au format Factur-X conformes, prêtes à être
                envoyées sur les plateformes PPF ou PDP.
              </p>
              <button className="btn btn-primary">Générer une facture</button>
              <span className="feature-cost">5 crédits</span>
            </div>

            <div className="feature-card">
              <div className="feature-icon">✅</div>
              <h3>Diagnostic de Conformité</h3>
              <p>
                Évaluez votre niveau de préparation à la réforme de la facturation
                électronique avec notre checklist interactive.
              </p>
              <button className="btn btn-primary">Lancer le diagnostic</button>
              <span className="feature-cost">Gratuit</span>
            </div>
          </div>
        </main>
      </div>
    </div>
  );
};

export default Dashboard;
