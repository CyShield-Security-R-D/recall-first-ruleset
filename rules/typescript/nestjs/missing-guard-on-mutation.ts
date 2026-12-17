import { Controller, Post, Put, Delete, UseGuards, Body, Param } from '@nestjs/common';
import { JwtAuthGuard } from './jwt-auth.guard';

@Controller('accounts')
export class AccountsController {
  // ruleid: vygl.typescript.nestjs.missing-guard-on-mutation
  @Delete(':id')
  remove(@Param('id') id: string) {
    return { removed: id };
  }

  @UseGuards(JwtAuthGuard)
  // ok: vygl.typescript.nestjs.missing-guard-on-mutation
  @Put(':id')
  update(@Param('id') id: string, @Body() body: unknown) {
    return { id, body };
  }
}

@UseGuards(JwtAuthGuard)
@Controller('billing')
export class BillingController {
  // ok: vygl.typescript.nestjs.missing-guard-on-mutation
  @Post('charge')
  charge(@Body() body: unknown) {
    return body;
  }
}
