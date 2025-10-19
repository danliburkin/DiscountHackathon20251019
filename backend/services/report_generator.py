"""
Professional Report Generator
Creates PDF reports for bank relationship managers
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from datetime import datetime
from typing import Dict, List
import io


def generate_banking_insights_report(
    session_data: Dict,
    analysis: Dict,
    recommendations: List[Dict],
    executive_summary: str,
    risk_assessment: Dict
) -> bytes:
    """
    Generate professional PDF report for banking insights
    
    Args:
        session_data: Session metadata
        analysis: Combined analysis results
        recommendations: Product recommendations
        executive_summary: AI-generated summary
        risk_assessment: Credit risk assessment
        
    Returns:
        PDF as bytes
    """
    
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
    story = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=22,
        textColor=colors.HexColor('#1a237e'),
        spaceAfter=20,
        alignment=1  # Center
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#283593'),
        spaceAfter=10,
        spaceBefore=15
    )
    
    # Header
    story.append(Paragraph("Banking Insights & Product Recommendations", title_style))
    story.append(Paragraph(f"Analysis Report", styles['Normal']))
    story.append(Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y at %H:%M')}", styles['Normal']))
    story.append(Spacer(1, 0.3*inch))
    
    # Executive Summary
    story.append(Paragraph("Executive Summary", heading_style))
    for para in executive_summary.split('\n\n'):
        if para.strip():
            story.append(Paragraph(para.strip(), styles['Normal']))
            story.append(Spacer(1, 0.1*inch))
    story.append(Spacer(1, 0.2*inch))
    
    # Financial Overview Table
    story.append(Paragraph("Financial Overview", heading_style))
    
    financial_data = [
        ['Metric', 'Value'],
        ['Analysis Period', session_data.get('period', 'N/A')],
        ['Average Monthly Revenue', f"₪{analysis['cash_flow']['average_monthly_revenue']:,.0f}"],
        ['Average Monthly Expenses', f"₪{analysis['cash_flow']['average_monthly_expenses']:,.0f}"],
        ['Revenue Growth Rate', f"{analysis['ratios']['growth_rate']:.1f}%"],
        ['Working Capital Ratio', f"{analysis['ratios']['working_capital_ratio']:.2f}"],
        ['Cash Flow Gaps Identified', str(len(analysis['cash_flow']['cash_flow_gaps']))],
        ['Risk Rating', risk_assessment.get('risk_rating', 'N/A').upper()],
        ['Credit Score Equivalent', str(risk_assessment.get('credit_score_equivalent', 'N/A'))],
    ]
    
    financial_table = Table(financial_data, colWidths=[3.5*inch, 2*inch])
    financial_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3f51b5')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#e8eaf6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#e8eaf6'), colors.white])
    ]))
    
    story.append(financial_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Recommended Products
    story.append(Paragraph("Recommended Banking Products", heading_style))
    story.append(Paragraph("Based on financial analysis, the following products are recommended:", styles['Normal']))
    story.append(Spacer(1, 0.15*inch))
    
    for i, rec in enumerate(recommendations[:3], 1):  # Top 3
        product = rec['product']
        priority_color = {
            'high': '#d32f2f',
            'medium': '#f57c00',
            'low': '#388e3c'
        }[rec['priority']]
        
        # Product header
        story.append(Paragraph(
            f"<b>{i}. {product['name_en']}</b> ({product['name_he']})",
            styles['Heading3']
        ))
        
        # Priority badge
        story.append(Paragraph(
            f"<font color='{priority_color}'><b>Priority: {rec['priority'].upper()}</b></font>",
            styles['Normal']
        ))
        story.append(Spacer(1, 0.05*inch))
        
        # Description
        story.append(Paragraph(f"<i>{product['description_en']}</i>", styles['Normal']))
        story.append(Spacer(1, 0.05*inch))
        
        # Details
        story.append(Paragraph(f"<b>Business Case:</b> {rec['reasoning']}", styles['Normal']))
        story.append(Paragraph(
            f"<b>Recommended Amount:</b> ₪{rec['recommended_amount']:,.0f}",
            styles['Normal']
        ))
        story.append(Paragraph(f"<b>Expected Benefits:</b> {rec['expected_benefit']}", styles['Normal']))
        story.append(Paragraph(
            f"<b>Regulatory Notes:</b> {rec['regulatory_notes']}",
            styles['Normal']
        ))
        story.append(Spacer(1, 0.2*inch))
    
    # Page break before risk assessment
    story.append(PageBreak())
    
    # Risk Assessment
    story.append(Paragraph("Credit Risk Assessment", heading_style))
    
    if 'key_strengths' in risk_assessment and 'key_concerns' in risk_assessment:
        story.append(Paragraph("<b>Key Strengths:</b>", styles['Normal']))
        for strength in risk_assessment['key_strengths']:
            story.append(Paragraph(f"• {strength}", styles['Normal']))
        story.append(Spacer(1, 0.15*inch))
        
        story.append(Paragraph("<b>Areas Requiring Attention:</b>", styles['Normal']))
        for concern in risk_assessment['key_concerns']:
            story.append(Paragraph(f"• {concern}", styles['Normal']))
        story.append(Spacer(1, 0.15*inch))
        
        story.append(Paragraph(
            f"<b>Recommended Credit Limit:</b> ₪{risk_assessment.get('recommended_credit_limit', 0):,.0f}",
            styles['Normal']
        ))
        story.append(Paragraph(
            f"<b>Collateral Requirement:</b> {risk_assessment.get('collateral_recommendation', 'N/A').title()}",
            styles['Normal']
        ))
        story.append(Paragraph(
            f"<b>Monitoring Frequency:</b> {risk_assessment.get('monitoring_frequency', 'N/A').title()}",
            styles['Normal']
        ))
    
    # Regulatory Disclaimer
    story.append(Spacer(1, 0.4*inch))
    story.append(Paragraph("Important Regulatory Disclaimer", heading_style))
    
    disclaimer_text = """
This report is generated through AI-powered analysis of financial data and is intended solely for 
informational and advisory purposes. All credit decisions are subject to the financial institution's 
credit policy, comprehensive underwriting process, and applicable regulatory requirements.

<b>Israeli Market:</b> Recommendations comply with Banking Supervision directives, including Directive 411 
(Credit Risk Management). Credit approval requires formal underwriting per Banking Licensing Law.

<b>US Market:</b> All recommendations subject to Equal Credit Opportunity Act (ECOA), Fair Lending laws, 
and bank credit policies. No commitment to lend is expressed or implied.

<b>Privacy:</b> Data handling complies with Israeli Privacy Protection Law and applicable US regulations.

This analysis does not constitute financial advice. Clients should consult with qualified banking 
professionals before making financial decisions.
"""
    
    for para in disclaimer_text.split('\n\n'):
        if para.strip():
            story.append(Paragraph(para.strip(), styles['Normal']))
            story.append(Spacer(1, 0.08*inch))
    
    # Build PDF
    doc.build(story)
    
    pdf_bytes = buffer.getvalue()
    buffer.close()
    
    return pdf_bytes

