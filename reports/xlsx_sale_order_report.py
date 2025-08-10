from odoo import http
from odoo.http import request
import io
import xlsxwriter


class SalesOrderReport(http.Controller):
    @http.route('/sale_order/reports/excel/<string:sale_order_id>', type='http', auth="user")
    def download_sale_order_report(self, sale_order_id):
        try:
            order_id = int(sale_order_id)
        except ValueError:
            # Handle cases where the ID is not a valid integer
            return request.not_found()
        sale_orders = request.env['sale.order'].browse([order_id])
        print(sale_orders)
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output,{'in_memory': True})
        worksheet = workbook.add_worksheet('sale_order')
        header_format = workbook.add_format({'bold': True,'bg_color':'#f0f0f0', 'border': 1, 'align': 'center', 'valign': 'vcenter'})
        string_format = workbook.add_format({'border': 1, 'align': 'center', 'valign': 'vcenter'})
        price_format = workbook.add_format({'num_format':'##,##00.00','border': 1, 'align': 'center', 'valign': 'vcenter'})
        headers = ['Costumer', 'Order Date', 'Payment Terms', 'Product', 'Quantity', 'Delivered', 'Invoiced', 'Unit Price','Taxes','Amount','Diemnsion']
        for col_num, header in enumerate(headers):
            worksheet.write(0, col_num, header, header_format)
        row_num = 1
        worksheet.write(row_num,0,sale_orders.partner_id.name, string_format)
        worksheet.write(row_num,1,sale_orders.date_order, string_format)
        worksheet.write(row_num, 2, sale_orders.payment_term_id.name, string_format)
        for line in sale_orders.order_line:
            worksheet.write(row_num, 3, line.product_template_id.name, string_format)
            worksheet.write(row_num, 4, line.product_uom_qty, string_format)
            worksheet.write(row_num, 5, line.qty_delivered, string_format)
            worksheet.write(row_num, 6, line.qty_invoiced, string_format)
            worksheet.write(row_num, 7, line.price_unit, price_format)
            worksheet.write(row_num, 8, ', '.join(line.tax_id.mapped('name')), string_format)
            worksheet.write(row_num, 9, line.price_subtotal, price_format)
            worksheet.write(row_num, 10, line.dimension, string_format)
            row_num+=1
        workbook.close()
        output.seek(0) #read the file from start in memory

        file_name = 'sale_order_report.xlsx'
        return request.make_response(output.getvalue(),
                                      headers={('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'),
                                               ('Content-Disposition', f'attachment; file_name={file_name}'),},)



